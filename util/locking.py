import functools
import logging
import os
import socket
import time
import uuid

import redis_lock
from opentelemetry import trace
from redis import BlockingConnectionPool, Redis, RedisError

logger = logging.getLogger(__name__)

# How often a GlobalLock with a blocking_timeout retries a lock held by someone else.
_BOUNDED_ACQUIRE_POLL_INTERVAL = 0.05

# A no-op tracer until util.metrics.otel installs a TracerProvider (FEATURE_OTEL_TRACING).
# Web, registry and secscan do in post_fork; background workers do only under QUAY_HOTRELOAD.
_tracer = trace.get_tracer(__name__)

# Size of each process's lock connection pool. For quay.io and stage.quay.io the connection
# pool is set to 1, for on-premise installations it's set to 10 connections per pool.
_LOCK_POOL_SIZE = 10
_PRODUCTION_LOCK_POOL_SIZE = 1
_PRODUCTION_HOSTNAMES = ("quay.io", "stage.quay.io")

# How long to wait for a free connection in the pool before treating Redis as unavailable.
_LOCK_POOL_TIMEOUT = 5


class _SkipFailedAcquireWarning(logging.Filter):
    """redis_lock logs a WARNING on every failed non-blocking acquire; GlobalLock's bounded poll
    (_acquire_before_deadline) calls acquire(blocking=False) up to blocking_timeout /
    _BOUNDED_ACQUIRE_POLL_INTERVAL times per wait, which would flood logs with an expected,
    already-handled event. GlobalLock logs its own WARNING once the deadline is reached."""

    def filter(self, record):
        return not record.getMessage().startswith("Failed to acquire Lock")


logging.getLogger("redis_lock.acquire").addFilter(_SkipFailedAcquireWarning())


class LockNotAcquiredException(Exception):
    """
    Exception raised if a GlobalLock could not be acquired.
    """


class LockPoolTimeout(LockNotAcquiredException):
    """
    Exception raised if no connection in the lock pool became free in tome, so who holds
    the lock is unknown. Unlike an unreachable Redis, this does not make it safe to
    proceed without it.
    """


def _is_pool_timeout(error):
    """
    BlockingConnectionPool raises a plain ConnectionError; only the message tells it
    apart.
    """
    return str(error) == "No connection available."


class LockAcquireTimeout(LockNotAcquiredException):
    """
    Exception raised if a GlobalLock with a blocking_timeout was still held by another holder
    when the timeout ran out, as opposed to Redis being unavailable.
    """

    def __init__(self, *args, holder=None):
        super().__init__(*args)
        self.holder = holder


def _redis_lock_factory(config):
    _redis_info = dict(config["USER_EVENTS_REDIS"])
    _redis_info.update(
        {
            "socket_connect_timeout": 5,
            "socket_timeout": 5,
        }
    )

    # Redis translates connection options into connection strings
    settings = Redis(**_redis_info).connection_pool

    # configure() runs before gunicorn forks its workers (due to preload_app = True). A pool
    # connects on first use and resets itself in a new process, so each worker gets its own socket
    # rather than sharing sockets and reading each other's replies.
    production = config.get("SERVER_HOSTNAME") in _PRODUCTION_HOSTNAMES
    pool = BlockingConnectionPool(
        connection_class=settings.connection_class,
        max_connections=_PRODUCTION_LOCK_POOL_SIZE if production else _LOCK_POOL_SIZE,
        timeout=_LOCK_POOL_TIMEOUT,
        **settings.connection_kwargs,
    )

    return functools.partial(redis_lock.Lock, Redis(connection_pool=pool))


class GlobalLock(object):
    """
    A lock object that blocks globally via Redis.
    """

    lock_factory = None
    _process_lock_role = None

    @classmethod
    def configure(cls, config, lock_role=None):
        if cls.lock_factory is None:
            cls.lock_factory = _redis_lock_factory(config)
        if lock_role is not None:
            cls._process_lock_role = lock_role

    def __init__(
        self, name, lock_ttl=600, auto_renewal=False, blocking_timeout=None, lock_role=None
    ):
        """
        :param blocking_timeout:
            Maximum number of seconds, measured across all retries, to wait for the lock.
            None (the default) blocks until the lock is acquired.
        """
        if GlobalLock.lock_factory is None:
            raise LockNotAcquiredException("GlobalLock not configured")

        self._lock_name = name
        self._lock_ttl = lock_ttl
        self._auto_renewal = auto_renewal
        self._blocking_timeout = blocking_timeout
        self._lock = None
        self._timed_out = False
        self._pool_timed_out = False

        # Identifies the current process to other waiters if this instance acquires the lock;
        # the uuid suffix keeps ids unique across concurrent GlobalLock instances in this same
        # process, so one greenlet's held lock is never mistaken for another's acquire attempt.
        # When _process_lock_role is set (by configure at worker startup), the role is the
        # first colon-delimited segment: "role:hostname:pid:uuid".  Without a role the first
        # segment is empty: ":hostname:pid:uuid".
        role = self.__class__._process_lock_role
        role_prefix = role if role else ""
        self._holder_id = "%s:%s:%s:%s" % (
            role_prefix,
            socket.gethostname(),
            os.getpid(),
            uuid.uuid4().hex[:8],
        )
        self._timed_out_holder = None

    def __enter__(self):
        if not self.acquire():
            if self._timed_out:
                raise LockAcquireTimeout(holder=self._timed_out_holder)
            if self._pool_timed_out:
                raise LockPoolTimeout(f"No free Redis connection for lock {self._lock_name}")
            raise LockNotAcquiredException()

    def __exit__(self, type, value, traceback):
        self.release()

    def acquire(self):
        with _tracer.start_as_current_span("GlobalLock.acquire") as span:
            span.set_attribute("lock.name", self._lock_name)
            span.set_attribute("lock.ttl", self._lock_ttl)
            if self._blocking_timeout is not None:
                span.set_attribute("lock.blocking_timeout", self._blocking_timeout)
            acquired = self._acquire()
            if acquired:
                span.set_attribute("lock.outcome", "acquired")
                span.set_attribute("lock.holder", self._holder_id)
            elif self._timed_out:
                span.set_attribute("lock.outcome", "timed_out")
                if self._timed_out_holder is not None:
                    span.set_attribute("lock.holder", self._timed_out_holder)
            else:
                span.set_attribute("lock.outcome", "error")
                span.set_status(trace.Status(trace.StatusCode.ERROR))
            return acquired

    def _acquire(self):
        logger.debug("Acquiring global lock %s", self._lock_name)
        try:
            self._lock = GlobalLock.lock_factory(
                self._lock_name,
                expire=self._lock_ttl,
                auto_renewal=self._auto_renewal,
                id=self._holder_id,
            )

            if self._blocking_timeout is None:
                acquired = self._lock.acquire()
            else:
                acquired = self._acquire_before_deadline()
            if not acquired:
                # Read the holder first: if that hits a pool timeout, this is not
                # a lock timeout.
                self._timed_out_holder = self._current_holder()
                self._timed_out = True
                logger.warning(
                    "Timed out acquiring lock %s (currently held by %s)",
                    self._lock_name,
                    self._timed_out_holder,
                )
                return False

            logger.debug("Acquired lock %s", self._lock_name)
            return True
        except RedisError as re:
            self._pool_timed_out = _is_pool_timeout(re)
            logger.warning("Could not connect to Redis for lock %s: %s", self._lock_name, re)
            return False
        except:
            logger.debug("Could not acquire lock %s", self._lock_name)
            return False

    def _acquire_before_deadline(self):
        # Poll with non-blocking SETs instead of redis_lock's blocking wait. That wait is a BLPOP
        # that keeps a pooled connection for its whole duration, so other greenlets' commands
        # (including the holder's release and extend) can queue behind waiters, and its timeout
        # restarts whenever a release wakes the waiter but another contender wins the lock.
        deadline = time.monotonic() + self._blocking_timeout
        while not self._lock.acquire(blocking=False):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return False
            time.sleep(min(_BOUNDED_ACQUIRE_POLL_INTERVAL, remaining))
        return True

    def _current_holder(self):
        try:
            return self._lock.get_owner_id()
        except RedisError as re:
            if _is_pool_timeout(re):
                raise
            return None

    def release(self):
        if self._lock is not None:
            logger.debug("Releasing lock %s", self._lock_name)
            try:
                self._lock.release()
            except RedisError as re:
                logger.debug(
                    "Could not connect to Redis for releasing lock %s: %s", self._lock_name, re
                )
            except:
                logger.debug("Could not release lock %s", self._lock_name)

            logger.debug("Released lock %s", self._lock_name)
            self._lock = None
