import hashlib
import logging
import os
import queue
import random
import re
import sys
import threading
import time
from collections import OrderedDict, namedtuple
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Callable, Optional

import gevent
import ldap
from gevent import monkey
from gevent.threadpool import ThreadPool
from ldap.controls import SimplePagedResultsControl
from ldap.filter import escape_filter_chars, filter_format

from data.model import InvalidRobotException
from data.model.user import (
    find_user_by_email,
    get_nonrobot_user,
    get_username,
    lookup_robot,
)
from data.users.federated import FederatedUsers, UserInformation
from util.itertoolrecipes import take

logger = logging.getLogger(__name__)

_DEFAULT_NETWORK_TIMEOUT = 10.0  # seconds
_DEFAULT_TIMEOUT = 10.0  # seconds
_DEFAULT_PAGE_SIZE = 1000
# setting config LDAP_FOLLOW_REFERRALS: 0 to disable referral lookups
_DEFAULT_REFERRALS = True
_DEFAULT_KEEPALIVE_IDLE = 10
_DEFAULT_KEEPALIVE_INTERVAL = 5
_DEFAULT_KEEPALIVE_PROBES = 3
_DEFAULT_CACHE_TTL = 60  # seconds
_DEFAULT_CACHE_MAX_SIZE = 1000  # max entries

# Defines the LDAP health check timeout in seconds, needs to be less than 10 seconds
# which is the operator probe limit.
_PING_TIMEOUT = 5.0

# Error messages that indicate transient/configuration failures - do not cache these
_TRANSIENT_ERROR_MESSAGES = frozenset(
    [
        "Failed to follow referral when looking up username",
    ]
)

# libldap does its own network i/o, which gevent cannot interrupt. These calls run in native
# threads so that a slow LDAP server doesn't stall every other request in the worker.
_BLOCKING_LDAP_METHODS = frozenset(
    ["simple_bind_s", "unbind_s", "search_s", "search_ext", "search", "result", "result3"]
)
_LDAP_THREADS = 10
_ldap_threadpool = None

LDAP_BAD_ADMIN_CREDENTIALS = "LDAP Admin dn or password is invalid"
LDAP_UNREACHABLE = "LDAP server is unavailable"
LDAP_OUTAGE_ERRORS = frozenset([LDAP_BAD_ADMIN_CREDENTIALS, LDAP_UNREACHABLE])


class LDAPUnavailableError(Exception):
    """
    Raised when LDAP cannot be queried for whatever reason, so the answer to the query is
    unknown.
    """


_UNAVAILABLE_ERRORS = (
    ldap.SERVER_DOWN,
    ldap.TIMEOUT,
    ldap.CONNECT_ERROR,
    ldap.UNAVAILABLE,
    ldap.BUSY,
)


def _capture(func, args, kwargs):
    try:
        return True, func(*args, **kwargs)
    except Exception as e:
        return False, e


def _run_ldap_call(func, *args, **kwargs):
    global _ldap_threadpool
    if not monkey.is_module_patched("socket"):
        return func(*args, **kwargs)

    # created on first use, so that each forked gunicorn worker gets its own.
    if _ldap_threadpool is None:
        _ldap_threadpool = ThreadPool(_LDAP_THREADS)

    succeeded, value = _ldap_threadpool.apply(_capture, (func, args, kwargs))
    if not succeeded:
        raise value
    return value


class _OffloadedConnection:
    """
    An LDAP connection whose network calls do not block the gevent loop.
    """

    def __init__(self, conn):
        self._conn = conn

    def __getattr__(self, name):
        attr = getattr(self._conn, name)
        if name not in _BLOCKING_LDAP_METHODS:
            return attr

        return lambda *args, **kwargs: _run_ldap_call(attr, *args, **kwargs)


class _LDAPTraceRedactor:
    """
    Wraps the LDAP output for password redaction when USERS_DEBUG is set.

    python-ldap emits method traces via ``pprint.pformat``. The DN and
    password of ``simple_bind`` calls may be single- or double-quoted
    depending on their content (e.g. a DN containing ``'`` is double-quoted
    by pprint), and at ``trace_level >= 2`` the library also pretty-prints
    the full result payload of every operation, which can include
    password-like attributes (e.g. ``userPassword``) returned by searches.

    To guard against split writes (where the header and argument tuple
    arrive in separate ``write()`` calls), this class buffers any data
    that contains a ``simple_bind`` header until the full bind tuple
    (ending with ``None, None), {``) is received.
    """

    _PY_STR = r"""(?:'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")"""

    _BIND_PW_RE = re.compile(
        r"(SimpleLDAPObject\.simple_bind\s*\n"
        r"\(\(" + _PY_STR + r",\s*)"
        r"(" + _PY_STR + r")"
        r"(\s*,\s*None\s*,\s*None\))",
    )

    # Matches password-like attribute keys (e.g. 'userPassword', 'unicodePwd')
    # and their list-of-literals values in pprint'd search results, e.g.
    #   'userPassword': [b'{PBKDF2-SHA512}...']
    # Literals may be comma-separated or implicitly concatenated across lines.
    # The separator is deliberately unambiguous (either comma-delimited or a
    # whitespace run, never both) so that pathological inputs cannot cause
    # exponential backtracking (CodeQL py/redos).
    _PW_ATTR_RE = re.compile(
        r"(?P<key>'(?:[^'\\]|\\.)*(?i:password|unicodepwd)(?:[^'\\]|\\.)*'\s*:\s*)"
        r"(?P<value>\[\s*(?:b?(?:\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*')(?:\s*,\s*|\s+)?)*\s*\])"
    )

    _BIND_HEADER_RE = re.compile(
        r"SimpleLDAPObject\.simple_bind",
    )

    _BIND_TUPLE_COMPLETE_RE = re.compile(
        r"None\s*,\s*None\)\s*,\s*\{",
    )

    def __init__(self, stream=None):
        self._stream = stream or sys.stdout
        self._buf = ""

    @classmethod
    def _redact(cls, data):
        data = cls._BIND_PW_RE.sub(r"\1'******'\3", data)
        return cls._PW_ATTR_RE.sub(r"\g<key>[b'******']", data)

    def write(self, data):
        data = self._buf + data
        self._buf = ""
        if self._BIND_HEADER_RE.search(data) and not self._BIND_TUPLE_COMPLETE_RE.search(data):
            self._buf = data
            return
        self._stream.write(self._redact(data))

    def flush(self):
        if self._buf:
            self._stream.write(self._redact(self._buf))
            self._buf = ""
        self._stream.flush()


_PW_KEY_RE = re.compile(r"password|unicodepwd", re.IGNORECASE)


def _redact_password_attributes(attrs):
    """
    Copy an LDAP attribute dict with the values of password-like keys
    (e.g. userPassword, unicodePwd) redacted, leaving all other attributes
    intact for debugging.
    """
    return {key: ["******"] if _PW_KEY_RE.search(key) else value for key, value in attrs.items()}


class LDAPCache:
    """
    Thread-safe in-memory TTL cache with LRU eviction for LDAP query results.

    Used to cache expensive LDAP lookups like superuser/restricted user checks
    that are performed frequently during request processing.

    Features:
    - TTL-based expiration
    - Maximum size with true LRU eviction (O(1))
    - Thread-safe operations
    """

    def __init__(
        self,
        default_ttl: int = _DEFAULT_CACHE_TTL,
        max_size: int = _DEFAULT_CACHE_MAX_SIZE,
    ):
        self._cache: OrderedDict[str, tuple[Any, datetime]] = OrderedDict()
        self._default_ttl = default_ttl
        self._max_size = max_size
        self._lock = threading.RLock()

    def get(self, key: str) -> Optional[Any]:
        """Get cached value if not expired, otherwise return None."""
        with self._lock:
            entry = self._cache.get(key)
            if entry is None:
                return None
            value, expires_at = entry
            if datetime.now() >= expires_at:
                del self._cache[key]
                return None
            # Move to end (most recently used)
            self._cache.move_to_end(key)
            return value

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Set cached value with TTL."""
        ttl = ttl if ttl is not None else self._default_ttl
        expires_at = datetime.now() + timedelta(seconds=ttl)
        with self._lock:
            if key in self._cache:
                # Update existing and move to end
                self._cache[key] = (value, expires_at)
                self._cache.move_to_end(key)
            else:
                # Evict if at capacity
                while len(self._cache) >= self._max_size:
                    self._cache.popitem(last=False)  # Remove oldest (first item)
                self._cache[key] = (value, expires_at)

    def size(self) -> int:
        """Return current cache size."""
        with self._lock:
            return len(self._cache)


class LDAPConnectionBuilder(object):
    def __init__(
        self,
        ldap_uri,
        user_dn,
        user_pw,
        allow_tls_fallback=False,
        timeout=None,
        network_timeout=None,
        referrals=_DEFAULT_REFERRALS,
    ):
        self._ldap_uri = ldap_uri
        self._user_dn = user_dn
        self._user_pw = user_pw
        self._allow_tls_fallback = allow_tls_fallback
        self._timeout = timeout
        self._network_timeout = network_timeout
        self._referrals = int(referrals)

    @property
    def admin_dn(self) -> str:
        return self._user_dn

    @property
    def admin_pw(self) -> str:
        return self._user_pw

    def get_connection(self):
        return LDAPConnection(
            self._ldap_uri,
            self._user_dn,
            self._user_pw,
            self._allow_tls_fallback,
            self._timeout,
            self._network_timeout,
            self._referrals,
        )

    def verify_bind(self, user_dn: str, password: str) -> bool:
        """Verify user credentials via a direct (non-pooled) connection."""
        try:
            with LDAPConnection(
                self._ldap_uri,
                user_dn,
                password,
                self._allow_tls_fallback,
                self._timeout,
                self._network_timeout,
                self._referrals,
            ):
                pass
            return True
        except ldap.INVALID_CREDENTIALS:
            return False


_POOL_IDLE_THRESHOLD = 30.0
_POOL_LIFETIME_JITTER = 0.2


@dataclass
class _PoolEntry:
    conn: Any
    created_at: float = field(default_factory=time.monotonic)
    last_used: float = field(default_factory=time.monotonic)
    is_overflow: bool = False
    lifetime_jitter: float = field(
        default_factory=lambda: random.uniform(1.0 - _POOL_LIFETIME_JITTER, 1.0)
    )


class LDAPConnectionPool:
    """Queue-based admin LDAP connection pool.

    Requires gevent monkey-patching (threading.Lock and queue.Queue must be
    patched). All Quay gunicorn configs call monkey.patch_all() before imports.
    Lazy-initialized so it is safe with preload_app=True (connections are
    created post-fork, per-worker).
    """

    def __init__(self, builder, pool_size=10, max_wait=5.0, connection_lifetime=300):
        self._builder = builder
        self._pool_size = pool_size
        self._max_wait = max_wait
        self._connection_lifetime = connection_lifetime
        self._queue = None
        self._lock = threading.Lock()
        self._total_created = 0

    def _ensure_pool(self):
        if self._queue is not None:
            return
        with self._lock:
            if self._queue is None:
                self._queue = queue.Queue(maxsize=self._pool_size)

    def _create_raw_connection(self):
        wrapper = self._builder.get_connection()
        try:
            return wrapper.__enter__()
        except Exception:
            try:
                wrapper.__exit__(*sys.exc_info())
            except Exception:
                pass
            raise

    def _create_with_slot(self, **entry_kwargs):
        """Reserve a capacity slot and create a connection. Rolls back on failure."""
        with self._lock:
            self._total_created += 1
        try:
            raw = self._create_raw_connection()
            return _PoolEntry(conn=raw, **entry_kwargs)
        except Exception:
            with self._lock:
                self._total_created -= 1
            raise

    def _replace(self, old_entry):
        """Discard an old connection and create a replacement in its slot."""
        self._discard(old_entry)
        return self._create_with_slot()

    def _discard(self, entry):
        with self._lock:
            self._total_created = max(0, self._total_created - 1)
        try:
            entry.conn.unbind_s()
        except Exception:
            pass

    def _health_check(self, entry):
        try:
            entry.conn.search_s("", ldap.SCOPE_BASE, "(objectClass=*)", ["1.1"])
            return True
        except Exception:
            return False

    def _checkout(self):
        self._ensure_pool()

        try:
            entry = self._queue.get(block=False)
        except queue.Empty:
            with self._lock:
                if self._total_created < self._pool_size:
                    self._total_created += 1
                    reserved = True
                else:
                    reserved = False

            if reserved:
                try:
                    raw = self._create_raw_connection()
                    return _PoolEntry(conn=raw)
                except Exception:
                    with self._lock:
                        self._total_created -= 1
                    raise

            try:
                entry = self._queue.get(block=True, timeout=self._max_wait)
            except queue.Empty:
                logger.warning(
                    "LDAP pool exhausted (size=%d, total=%d), creating overflow connection",
                    self._pool_size,
                    self._total_created,
                )
                return self._create_with_slot(is_overflow=True)

        now = time.monotonic()

        effective_lifetime = self._connection_lifetime * entry.lifetime_jitter
        if (now - entry.created_at) >= effective_lifetime:
            logger.debug("LDAP pooled connection exceeded lifetime, rotating")
            return self._replace(entry)

        if (now - entry.last_used) >= _POOL_IDLE_THRESHOLD:
            if not self._health_check(entry):
                logger.debug("LDAP pooled connection failed health check, replacing")
                return self._replace(entry)

        entry.last_used = now
        return entry

    def _return(self, entry, error_occurred=False):
        if error_occurred or entry.is_overflow:
            self._discard(entry)
            return

        effective_lifetime = self._connection_lifetime * entry.lifetime_jitter
        if (time.monotonic() - entry.created_at) >= effective_lifetime:
            self._discard(entry)
            return

        try:
            self._queue.put_nowait(entry)
        except queue.Full:
            self._discard(entry)

    def verify_bind(self, user_dn: str, password: str) -> bool:
        """Verify user credentials via bind-and-revert on a pooled connection.

        Binds as the user to check their password, then immediately rebinds
        as admin to restore the connection identity. If the admin rebind
        fails, the connection is discarded (never returned in wrong state).
        """
        entry = self._checkout()
        try:
            entry.conn.simple_bind_s(user_dn, password)
        except ldap.INVALID_CREDENTIALS:
            try:
                entry.conn.simple_bind_s(self._builder.admin_dn, self._builder.admin_pw)
                entry.last_used = time.monotonic()
                self._return(entry)
            except Exception:
                self._discard(entry)
            return False
        except Exception as e:
            self._discard(entry)
            if isinstance(e, _UNAVAILABLE_ERRORS):
                self.flush()
            raise

        try:
            entry.conn.simple_bind_s(self._builder.admin_dn, self._builder.admin_pw)
            entry.last_used = time.monotonic()
            self._return(entry)
        except Exception:
            logger.warning(
                "LDAP admin rebind failed after user verification, discarding connection"
            )
            self._discard(entry)

        return True

    def get_connection(self) -> "_PooledConnectionContext":
        return _PooledConnectionContext(self)

    def flush(self):
        """
        Discards all active connections. When one connection starts failing, the others are likely
        dead too.
        """
        self._ensure_pool()
        for _ in range(self._queue.qsize()):
            try:
                entity = self._queue.get(block=False)
            except queue.Empty:
                return
            self._discard(entity)


class _PooledConnectionContext:
    def __init__(self, pool: LDAPConnectionPool) -> None:
        self._pool = pool
        self._entry: Optional[_PoolEntry] = None

    def __enter__(self):
        self._entry = self._pool._checkout()
        return self._entry.conn

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and issubclass(exc_type, _UNAVAILABLE_ERRORS):
            self._pool.flush()

        if self._entry is not None:
            self._pool._return(self._entry, error_occurred=exc_type is not None)
            self._entry = None


class LDAPConnection(object):
    def __init__(
        self,
        ldap_uri,
        user_dn,
        user_pw,
        allow_tls_fallback=False,
        timeout=None,
        network_timeout=None,
        referrals=_DEFAULT_REFERRALS,
    ):
        self._ldap_uri = ldap_uri
        self._user_dn = user_dn
        self._user_pw = user_pw
        self._allow_tls_fallback = allow_tls_fallback
        self._timeout = timeout
        self._network_timeout = network_timeout
        self._referrals = int(referrals)
        self._conn = None

    def __enter__(self):
        trace_level = 2 if os.environ.get("USERS_DEBUG") == "1" else 0

        if trace_level:
            self._conn = ldap.initialize(
                self._ldap_uri, trace_level=trace_level, trace_file=_LDAPTraceRedactor()
            )
        else:
            self._conn = ldap.initialize(self._ldap_uri, trace_level=trace_level)

        self._conn.set_option(ldap.OPT_REFERRALS, self._referrals)
        self._conn.set_option(
            ldap.OPT_NETWORK_TIMEOUT, self._network_timeout or _DEFAULT_NETWORK_TIMEOUT
        )
        self._conn.set_option(ldap.OPT_TIMEOUT, self._timeout or _DEFAULT_TIMEOUT)
        self._conn.set_option(ldap.OPT_X_KEEPALIVE_IDLE, _DEFAULT_KEEPALIVE_IDLE)
        self._conn.set_option(ldap.OPT_X_KEEPALIVE_INTERVAL, _DEFAULT_KEEPALIVE_INTERVAL)
        self._conn.set_option(ldap.OPT_X_KEEPALIVE_PROBES, _DEFAULT_KEEPALIVE_PROBES)
        self._conn.set_option(ldap.OPT_RESTART, ldap.OPT_ON)

        if self._allow_tls_fallback:
            logger.debug("TLS Fallback enabled in LDAP")
            self._conn.set_option(ldap.OPT_X_TLS_TRY, 1)

        # Must come _after_ all other TLS options
        self._conn.set_option(ldap.OPT_X_TLS_NEWCTX, ldap.OPT_OFF)

        self._conn = _OffloadedConnection(self._conn)

        self._conn.simple_bind_s(self._user_dn, self._user_pw)
        return self._conn

    def __exit__(self, exc_type, value, tb):
        self._conn.unbind_s()


class LDAPUsers(FederatedUsers):
    _LDAPResult = namedtuple("_LDAPResult", ["dn", "attrs"])

    def __init__(
        self,
        ldap_uri,
        base_dn,
        admin_dn,
        admin_passwd,
        user_rdn,
        uid_attr,
        email_attr,
        memberof_attr="memberOf",
        allow_tls_fallback=False,
        secondary_user_rdns=None,
        requires_email=True,
        timeout=None,
        network_timeout=None,
        force_no_pagination=False,
        ldap_user_filter=None,
        ldap_superuser_filter=None,
        ldap_global_readonly_superuser_filter=None,
        ldap_restricted_user_filter=None,
        ldap_referrals=_DEFAULT_REFERRALS,
        enable_caching=False,
        cache_ttl=_DEFAULT_CACHE_TTL,
        connection_pooling=True,
        pool_size=10,
        pool_max_wait=5.0,
        pool_connection_lifetime=300,
    ):
        super(LDAPUsers, self).__init__("ldap", requires_email)

        builder = LDAPConnectionBuilder(
            ldap_uri,
            admin_dn,
            admin_passwd,
            allow_tls_fallback,
            timeout,
            network_timeout,
            referrals=ldap_referrals,
        )

        # builder for a non-pooled health checker
        self._health_check_builder = builder

        if connection_pooling:
            self._ldap = LDAPConnectionPool(
                builder, pool_size, pool_max_wait, pool_connection_lifetime
            )
        else:
            self._ldap = builder
        self._ldap_uri = ldap_uri
        self._uid_attr = uid_attr
        self._email_attr = email_attr
        self._memberof_attr = memberof_attr
        self._allow_tls_fallback = allow_tls_fallback
        self._requires_email = requires_email
        self._force_no_pagination = force_no_pagination
        self._ldap_user_filter = ldap_user_filter
        self._ldap_superuser_filter = ldap_superuser_filter
        self._ldap_global_readonly_superuser_filter = ldap_global_readonly_superuser_filter
        self._ldap_restricted_user_filter = ldap_restricted_user_filter
        self._ldap_referrals = int(ldap_referrals)

        # Initialize cache if enabled
        self._cache: Optional[LDAPCache] = (
            LDAPCache(default_ttl=cache_ttl) if enable_caching else None
        )

        # Note: user_rdn is a list of RDN pieces (for historical reasons), and secondary_user_rds
        # is a list of RDN strings.
        relative_user_dns = [",".join(user_rdn)] + (secondary_user_rdns or [])

        def get_full_rdn(relative_dn):
            prefix = relative_dn.split(",") if relative_dn else []
            return ",".join(prefix + base_dn)

        # Create the set of full DN paths.
        self._user_dns = [get_full_rdn(relative_dn) for relative_dn in relative_user_dns]
        self._base_dn = ",".join(base_dn)

        self._pending_ping = None

    def _cache_key(self, prefix: str, username_or_email: str) -> str:
        """Generate a safe cache key by hashing the username/email."""
        normalized = username_or_email.lower().strip()
        key_hash = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
        return f"{prefix}:{key_hash}"

    def _cached_permission_check(
        self,
        cache_prefix: str,
        username_or_email: str,
        lookup_fn: Callable[[], tuple[Any, Optional[str]]],
        log_name: str,
    ) -> bool:
        """
        Perform a permission check with caching.

        Args:
            cache_prefix: Prefix for the cache key (e.g., "superuser")
            username_or_email: The user identifier
            lookup_fn: Function to call for the actual LDAP lookup
            log_name: Human-readable name for logging

        Returns:
            True if user has the permission, False otherwise
        """
        if not username_or_email:
            return False

        try:
            lookup_robot(username_or_email)
            return False  # Robots are not in LDAP
        except InvalidRobotException:
            pass

        cache_key = self._cache_key(cache_prefix, username_or_email)
        if self._cache is not None:
            cached = self._cache.get(cache_key)
            if cached is not None:
                logger.debug(
                    "Cache hit for %s check: key=%s result=%s", log_name, cache_key, cached
                )
                return cached

        logger.debug("Looking up LDAP %s with key=%s", log_name, cache_key)
        found_user, err_msg = lookup_fn()
        result = found_user is not None

        if found_user is None:
            logger.debug("LDAP %s not found for key=%s: %s", log_name, cache_key, err_msg)
        else:
            logger.debug("Found %s for LDAP key=%s", log_name, cache_key)

        # Cache the result only if not a transient error
        if self._cache is not None and err_msg not in _TRANSIENT_ERROR_MESSAGES:
            self._cache.set(cache_key, result)

        return result

    def _get_ldap_referral_dn(self, referral_exception):
        logger.debug("Got referral: %s", referral_exception.args[0])
        if not referral_exception.args[0] or not referral_exception.args[0].get("info"):
            logger.debug("LDAP referral missing info block")
            return None

        referral_info = referral_exception.args[0]["info"]
        if not referral_info.startswith("Referral:\n"):
            logger.debug("LDAP referral missing Referral header")
            return None

        referral_uri = referral_info[len("Referral:\n") :]
        if not referral_uri.startswith("ldap:///"):
            logger.debug("LDAP referral URI does not start with ldap:///")
            return None

        referral_dn = referral_uri[len("ldap:///") :]
        return referral_dn

    def _add_filter(self, query, user_filter):
        if not query.startswith("(") or not query.endswith(")"):
            query = "(%s)" % query

        if not user_filter.startswith("(") or not user_filter.endswith(")"):
            user_filter = "(%s)" % user_filter

        assert user_filter.startswith("(") and user_filter.endswith(")")
        assert query.startswith("(") and query.endswith(")")
        return "(&{0}{1})".format(query, user_filter)

    def _add_user_filter(self, query):
        if not self._ldap_user_filter:
            return query

        user_filter = self._ldap_user_filter

        return self._add_filter(query, self._ldap_user_filter)

    def _add_superuser_filter(self, query):
        assert self._ldap_superuser_filter
        return self._add_filter(query, self._ldap_superuser_filter)

    def _add_global_readonly_superuser_filter(self, query):
        assert self._ldap_global_readonly_superuser_filter
        return self._add_filter(query, self._ldap_global_readonly_superuser_filter)

    def _add_restricted_user_filter(self, query):
        assert self._ldap_restricted_user_filter
        return self._add_filter(query, self._ldap_restricted_user_filter)

    def _ldap_user_search_with_rdn(
        self,
        conn,
        username_or_email,
        user_search_dn,
        suffix="",
        filter_superusers=False,
        filter_restricted_users=False,
        filter_global_readonly_superusers=False,
    ):
        query = "(|({0}={2}{3})({1}={2}{3}))".format(
            self._uid_attr, self._email_attr, escape_filter_chars(username_or_email), suffix
        )

        query = self._add_user_filter(query)

        if filter_restricted_users:
            if not self._ldap_restricted_user_filter:
                return (None, "Username not found")

            query = self._add_restricted_user_filter(query)

        elif filter_superusers:
            if not self._ldap_superuser_filter:
                return (None, "Superuser username not found")

            query = self._add_superuser_filter(query)
        elif filter_global_readonly_superusers:
            if not self._ldap_global_readonly_superuser_filter:
                return (None, "Global readonly superuser username not found")

            query = self._add_global_readonly_superuser_filter(query)

        logger.debug("Conducting user search: %s under %s", query, user_search_dn)
        try:
            return (conn.search_s(user_search_dn, ldap.SCOPE_SUBTREE, query), None)
        except ldap.REFERRAL as re:
            referral_dn = self._get_ldap_referral_dn(re)
            if not referral_dn:
                return (None, "Failed to follow referral when looking up username")

            try:
                subquery = "(%s=%s)" % (self._uid_attr, username_or_email)
                subquery = self._add_user_filter(subquery)
                return (conn.search_s(referral_dn, ldap.SCOPE_BASE, subquery), None)
            except ldap.LDAPError:
                logger.debug("LDAP referral search exception")
                return (None, "Username not found")

        except _UNAVAILABLE_ERRORS as ldaperr:
            logger.debug("Failed to contact LDAP server")
            raise

        except ldap.LDAPError:
            logger.debug("LDAP search exception")
            return (None, "Username not found")

    def _ldap_user_search(
        self,
        username_or_email,
        limit=20,
        suffix="",
        filter_superusers=False,
        filter_restricted_users=False,
        filter_global_readonly_superusers=False,
    ):
        if not username_or_email:
            return (None, "Empty username/email")

        try:
            lookup_robot(username_or_email)
            return (None, f"LDAP lookup for robots disabled {username_or_email}")
        except InvalidRobotException:
            # continue with LDAP lookup
            pass

        try:
            with self._ldap.get_connection() as conn:
                logger.debug("Incoming username or email param: %s", username_or_email.__repr__())

                pairs = []
                err_msg = None
                for user_search_dn in self._user_dns:
                    pairs, err_msg = self._ldap_user_search_with_rdn(
                        conn,
                        username_or_email,
                        user_search_dn,
                        suffix=suffix,
                        filter_superusers=filter_superusers,
                        filter_restricted_users=filter_restricted_users,
                        filter_global_readonly_superusers=filter_global_readonly_superusers,
                    )
                    if pairs is not None and len(pairs) > 0:
                        break

                if err_msg is not None:
                    return (None, err_msg)

                dn_lst = [pair[0] for pair in pairs]
                logger.debug("Found matching DNs: %s" % dn_lst)

                results = [LDAPUsers._LDAPResult(*pair) for pair in take(limit, pairs)]

                # Filter out pairs without DNs. Some LDAP impls will return such pairs.
                with_dns = [result for result in results if result.dn]
                return (with_dns, None)
        except ldap.INVALID_CREDENTIALS as e:
            raise LDAPUnavailableError(LDAP_BAD_ADMIN_CREDENTIALS) from e
        except _UNAVAILABLE_ERRORS as e:
            raise LDAPUnavailableError(LDAP_UNREACHABLE) from e

    def _ldap_single_user_search(
        self,
        username_or_email,
        filter_superusers=False,
        filter_restricted_users=False,
        filter_global_readonly_superusers=False,
    ):
        try:
            lookup_robot(username_or_email)
            return (None, f"LDAP lookup for robots disabled {username_or_email}")
        except InvalidRobotException:
            # continue with LDAP lookup
            pass

        with_dns, err_msg = self._ldap_user_search(
            username_or_email,
            filter_superusers=filter_superusers,
            filter_restricted_users=filter_restricted_users,
            filter_global_readonly_superusers=filter_global_readonly_superusers,
        )
        if err_msg is not None:
            return (None, err_msg)

        # Make sure we have at least one result.
        if len(with_dns) < 1:
            return (None, "Invalid username or password.")

        # If we have found a single pair, then return it.
        if len(with_dns) == 1:
            return (with_dns[0], None)

        # Otherwise, there are multiple pairs with DNs, so find the one with the mail
        # attribute (if any).
        with_mail = [result for result in with_dns if result.attrs.get(self._email_attr)]
        return (with_mail[0] if with_mail else with_dns[0], None)

    def _build_user_information(self, response):
        if not response.get(self._uid_attr):
            return (None, 'Missing uid field "%s" in user record' % self._uid_attr)

        if self._requires_email and not response.get(self._email_attr):
            return (None, 'Missing mail field "%s" in user record' % self._email_attr)

        try:
            username = response[self._uid_attr][0].decode("utf-8")
        except (UnicodeDecodeError, AttributeError):
            username = response[self._uid_attr][0]
        try:
            email = response.get(self._email_attr, [None])[0].decode("utf-8")
        except (UnicodeDecodeError, AttributeError):
            email = response.get(self._email_attr, [None])[0]

        return (UserInformation(username=username, email=email, id=username), None)

    def _check_new_connection(self):
        """
        Spawns a new non-pooled connection towards LDAP to check if it's available.

        We want a new connection here on every health check, just like in database's case.
        Pooled connections are already established and binds might work on them still, which
        would skew the results of the health check.
        """
        try:
            with self._health_check_builder.get_connection():
                pass
        except ldap.INVALID_CREDENTIALS:
            return (False, LDAP_BAD_ADMIN_CREDENTIALS)
        except ldap.LDAPError as lde:
            logger.debug("LDAP health check error: %s", lde)
            return (False, LDAP_UNREACHABLE)

        logger.debug("LDAP healthy")
        return (True, None)

    def ping(self):
        """
        Returns whether a new connection to LDAP can be opened and bound as the admin,
        waiting no longer than _PING_TIMEOUT for the answer.
        """
        if self._pending_ping is None or self._pending_ping.ready():
            self._pending_ping = gevent.spawn(self._check_new_connection)

        try:
            return self._pending_ping.get(timeout=_PING_TIMEOUT)
        except gevent.Timeout:
            return (False, LDAP_UNREACHABLE)

    def at_least_one_user_exists(self, filter_superusers=False, filter_restricted_users=False):
        logger.debug("Checking if any users exist in LDAP")
        has_pagination = not self._force_no_pagination
        try:
            with self._ldap.get_connection() as conn:
                for user_search_dn in self._user_dns:
                    search_flt = "(objectClass=*)"

                    search_flt = self._add_user_filter(search_flt)

                    if filter_restricted_users:
                        if self._ldap_restricted_user_filter:
                            search_flt = self._add_restricted_user_filter(search_flt)
                        else:
                            return (False, "Restricted user filter not set")
                    elif filter_superusers:
                        if self._ldap_superuser_filter:
                            search_flt = self._add_superuser_filter(search_flt)
                        else:
                            return (False, "Superuser filter not set")

                    lc = ldap.controls.libldap.SimplePagedResultsControl(
                        criticality=True, size=1, cookie=""
                    )
                    try:
                        if has_pagination:
                            msgid = conn.search_ext(
                                user_search_dn, ldap.SCOPE_SUBTREE, search_flt, serverctrls=[lc]
                            )
                            _, rdata, _, _serverctrls = conn.result3(msgid)
                        else:
                            msgid = conn.search(user_search_dn, ldap.SCOPE_SUBTREE, search_flt)
                            _, rdata = conn.result(msgid)

                        for _entry in rdata:  # Handles both lists and iterators.
                            return (True, None)

                    except ldap.LDAPError as lde:
                        return (False, str(lde) or "Could not find DN %s" % user_search_dn)

            return (False, None)
        except ldap.INVALID_CREDENTIALS:
            return (None, LDAP_BAD_ADMIN_CREDENTIALS)

    def get_user(self, username_or_email):
        """
        Looks up a username or email in LDAP.
        """
        logger.debug("Looking up LDAP username or email %s", username_or_email)

        try:
            found_user, err_msg = self._ldap_single_user_search(username_or_email)
        except LDAPUnavailableError as e:
            return (None, str(e))

        if err_msg is not None:
            return (None, err_msg)

        logger.debug("Found user for LDAP username or email %s", username_or_email)
        _, found_response = found_user
        return self._build_user_information(found_response)

    def query_users(self, query, limit=20):
        """
        Queries LDAP for matching users.
        """
        if not query:
            return (None, self.federated_service, "Empty query")

        logger.debug("Got query %s with limit %s", query, limit)

        try:
            results, err_msg = self._ldap_user_search(query, limit=limit, suffix="*")
        except LDAPUnavailableError as e:
            return (None, self.federated_service, str(e))

        if err_msg is not None:
            return (None, self.federated_service, err_msg)

        final_results = []
        for result in results[0:limit]:
            credentials, err_msg = self._build_user_information(result.attrs)
            if err_msg is not None:
                continue

            final_results.append(credentials)

        logger.debug("For query %s found results %s", query, final_results)
        return (final_results, self.federated_service, None)

    def _verify_password(self, found_dn, password):
        """Verify password via self._ldap.verify_bind (works for both pool and builder)."""
        try:
            return self._ldap.verify_bind(found_dn, password)
        except ldap.REFERRAL as re:
            referral_dn = self._get_ldap_referral_dn(re)
            if not referral_dn:
                return False
            try:
                return self._ldap.verify_bind(referral_dn, password)
            except ldap.INVALID_CREDENTIALS:
                return False

    def verify_credentials(self, username_or_email, password):
        """
        Verify the credentials with LDAP.
        """
        # Make sure that even if the server supports anonymous binds, we don't allow it
        if not password:
            return (None, "Anonymous binding not allowed.")

        try:
            found_user, err_msg = self._ldap_single_user_search(username_or_email)
        except LDAPUnavailableError as e:
            return (None, str(e))

        if found_user is None:
            return (None, err_msg)

        found_dn, found_response = found_user
        logger.debug("Found user for LDAP username %s; validating password", username_or_email)
        logger.debug("DN %s found: %s", found_dn, _redact_password_attributes(found_response))

        # First validate the password by binding as the user
        try:
            password_ok = self._verify_password(found_dn, password)
        except ldap.INVALID_CREDENTIALS:
            # wrong password for the admin bind user returns None with the error message
            return (None, LDAP_BAD_ADMIN_CREDENTIALS)
        except _UNAVAILABLE_ERRORS:
            return (None, LDAP_UNREACHABLE)

        if not password_ok:
            logger.debug("Invalid LDAP credentials")
            return (None, "Invalid username or password.")

        return self._build_user_information(found_response)

    def service_metadata(self):
        return {
            "base_dn": self._base_dn,
        }

    def check_group_lookup_args(self, group_lookup_args, disable_pagination=False):
        if not group_lookup_args.get("group_dn"):
            return (False, "Missing group_dn")

        it, err = self.iterate_group_members(
            group_lookup_args, page_size=1, disable_pagination=disable_pagination
        )
        if err is not None:
            return (False, err)

        try:
            if not next(it, False):
                return (False, "Group does not exist or is empty")
            return (True, None)
        except LDAPUnavailableError as e:
            return (False, str(e))
        finally:
            it.close()

    def iterate_group_members(self, group_lookup_args, page_size=None, disable_pagination=False):
        try:
            with self._ldap.get_connection():
                pass
        except ldap.INVALID_CREDENTIALS:
            return (None, LDAP_BAD_ADMIN_CREDENTIALS)
        except ldap.LDAPError:
            return (None, LDAP_UNREACHABLE)

        group_dn = group_lookup_args["group_dn"]
        memberof_attr = self._memberof_attr
        page_size = page_size or _DEFAULT_PAGE_SIZE
        return (
            self._iterate_members_or_fail(group_dn, memberof_attr, page_size, disable_pagination),
            None,
        )

    def is_superuser(self, username_or_email: str) -> bool:
        return self._cached_permission_check(
            cache_prefix="superuser",
            username_or_email=username_or_email,
            lookup_fn=lambda: self._ldap_single_user_search(
                username_or_email, filter_superusers=True
            ),
            log_name="superuser",
        )

    def has_superusers(self) -> bool:
        has_superusers, _ = self.at_least_one_user_exists(filter_superusers=True)
        return has_superusers

    def is_global_readonly_superuser(self, username_or_email: str) -> bool:
        return self._cached_permission_check(
            cache_prefix="global_readonly_superuser",
            username_or_email=username_or_email,
            lookup_fn=lambda: self._ldap_single_user_search(
                username_or_email, filter_global_readonly_superusers=True
            ),
            log_name="global readonly superuser",
        )

    def is_restricted_user(self, username_or_email: str) -> bool:
        if not username_or_email:
            return False

        if self._ldap_restricted_user_filter is None:
            return True

        return self._cached_permission_check(
            cache_prefix="restricted_user",
            username_or_email=username_or_email,
            lookup_fn=lambda: self._ldap_single_user_search(
                username_or_email, filter_restricted_users=True
            ),
            log_name="restricted user",
        )

    def has_restricted_users(self) -> bool:
        if self._ldap_restricted_user_filter is None and self.at_least_one_user_exists():
            return True

        has_restricted_users, _ = self.at_least_one_user_exists(filter_restricted_users=True)
        return has_restricted_users

    def _iterate_members_or_fail(self, *args):
        """
        Iterates through all members of a specific group. If any errors are raised, ensure that
        the partially returned result is not used (all or nothing).
        """
        try:
            yield from self._iterate_members(*args)
        except ldap.LDAPError as e:
            raise LDAPUnavailableError(LDAP_UNREACHABLE) from e

    def _iterate_members(self, group_dn, memberof_attr, page_size, disable_pagination):
        """
        Iterates through members of a provided group dn, raising an error if it occurs.
        """
        has_pagination = not (self._force_no_pagination or disable_pagination)
        with self._ldap.get_connection() as conn:
            search_flt = filter_format("(%s=%s,%s)", (memberof_attr, group_dn, self._base_dn))
            search_flt = self._add_user_filter(search_flt)

            attributes = [self._uid_attr, self._email_attr]

            for user_search_dn in self._user_dns:
                lc = ldap.controls.libldap.SimplePagedResultsControl(
                    criticality=True, size=page_size, cookie=""
                )

                # Conduct the initial search for users that are a member of the group.
                logger.debug(
                    "Conducting LDAP search of DN: %s and filter %s",
                    user_search_dn,
                    search_flt,
                )
                try:
                    if has_pagination:
                        msgid = conn.search_ext(
                            user_search_dn,
                            ldap.SCOPE_SUBTREE,
                            search_flt,
                            serverctrls=[lc],
                            attrlist=attributes,
                        )
                    else:
                        msgid = conn.search(
                            user_search_dn,
                            ldap.SCOPE_SUBTREE,
                            search_flt,
                            attrlist=attributes,
                        )
                except ldap.LDAPError as lde:
                    logger.exception(
                        "Got error when trying to search %s with filter %s: %s",
                        user_search_dn,
                        search_flt,
                        str(lde),
                    )
                    raise

                while True:
                    found_results = 0
                    try:
                        if has_pagination:
                            _, rdata, _, serverctrls = conn.result3(msgid)
                        else:
                            _, rdata = conn.result(msgid)

                        # Yield any users found.
                        for userdata in rdata:
                            found_results = found_results + 1
                            if isinstance(userdata[1], list):
                                # we do not follow referrals here
                                continue
                            yield self._build_user_information(userdata[1])

                        logger.debug(
                            "Found %s users in group %s; %s",
                            found_results,
                            user_search_dn,
                            search_flt,
                        )
                    except ldap.NO_SUCH_OBJECT as nsoe:
                        logger.debug(
                            "NSO when trying to lookup results of search %s with filter %s: %s",
                            user_search_dn,
                            search_flt,
                            str(nsoe),
                        )
                    except ldap.LDAPError as lde:
                        logger.exception(
                            "Error when trying to lookup results of search %s with filter %s: %s",
                            user_search_dn,
                            search_flt,
                            str(lde),
                        )
                        raise

                    # If no additional results, nothing more to do.
                    if not found_results:
                        break

                    # If pagination is disabled, nothing more to do.
                    if not has_pagination:
                        logger.debug("Pagination is disabled, no further queries")
                        break

                    # Filter down the controls with which the server responded, looking for the paging
                    # control type. If not found, then the server does not support pagination and we already
                    # got all of the results.
                    pctrls = [
                        control
                        for control in serverctrls
                        if control.controlType
                        == ldap.controls.SimplePagedResultsControl.controlType
                    ]

                    if pctrls:
                        # Server supports pagination. Update the cookie so the next search finds the next page,
                        # then conduct the next search.
                        cookie = lc.cookie = pctrls[0].cookie
                        if cookie:
                            logger.debug(
                                "Pagination is supported for this LDAP server; trying next page"
                            )
                            msgid = conn.search_ext(
                                user_search_dn,
                                ldap.SCOPE_SUBTREE,
                                search_flt,
                                serverctrls=[lc],
                                attrlist=attributes,
                            )
                            continue
                        else:
                            # No additional results.
                            logger.debug(
                                "Pagination is supported for this LDAP server but on last page"
                            )
                            break
                    else:
                        # Pagination is not supported.
                        logger.debug("Pagination is not supported for this LDAP server")
                        break
