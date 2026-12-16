# pylint: disable=old-style-class,no-init
from __future__ import annotations

import hashlib
import inspect
import logging
import os
import string
import struct
import sys
import time
import uuid
from collections import defaultdict, namedtuple
from contextlib import contextmanager
from datetime import datetime
from enum import Enum, IntEnum, unique
from random import SystemRandom, uniform

import resumablesha256 as rehash
import toposort
from cachetools.func import lru_cache
from peewee import *
from peewee import Function, __exception_wrapper__  # type: ignore
from playhouse.pool import (
    MaxConnectionsExceeded,
    PooledDatabase,
    PooledMySQLDatabase,
    PooledPostgresqlDatabase,
    PooledSqliteDatabase,
)
from sqlalchemy.engine.url import make_url

from data.encryption import FieldEncrypter
from data.estimate import mysql_estimate_row_count, normal_row_count
from data.fields import (
    Base64BinaryField,
    CredentialField,
    EncryptedCharField,
    EncryptedTextField,
)
from data.fields import EnumField as ClientEnumField
from data.fields import (
    FullIndexedCharField,
    FullIndexedTextField,
    JSONField,
    ResumableSHA1Field,
    ResumableSHA256Field,
)
from data.readreplica import (
    ReadOnlyConfig,
    ReadReplicaSupportedModel,
    disallow_replica_use,
)
from data.text import match_like, match_mysql, regex_search, regex_sqlite
from util.metrics.prometheus import (
    db_close_calls,
    db_connect_calls,
    db_pooled_connections_available,
    db_pooled_connections_in_use,
)
from util.names import urn_generator
from util.validation import validate_postgres_precondition

logger = logging.getLogger(__name__)

DEFAULT_DB_CONNECT_TIMEOUT = 10  # seconds

DEFAULT_PROXY_CACHE_EXPIRATION = 86400  # 24 hours, in seconds


# IMAGE_NOT_SCANNED_ENGINE_VERSION is the version found in security_indexed_engine when the
# image has not yet been scanned.
IMAGE_NOT_SCANNED_ENGINE_VERSION = -1

schemedriver = namedtuple("schemedriver", ["driver", "pooled_driver"])

_SCHEME_DRIVERS = {
    "mysql": schemedriver(MySQLDatabase, PooledMySQLDatabase),
    "mysql+pymysql": schemedriver(MySQLDatabase, PooledMySQLDatabase),
    "sqlite": schemedriver(SqliteDatabase, PooledSqliteDatabase),
    "postgresql": schemedriver(PostgresqlDatabase, PooledPostgresqlDatabase),
    "postgresql+psycopg2": schemedriver(PostgresqlDatabase, PooledPostgresqlDatabase),
}


SCHEME_MATCH_FUNCTION = {
    "mysql": match_mysql,
    "mysql+pymysql": match_mysql,
    "sqlite": match_like,
    "postgresql": match_like,
    "postgresql+psycopg2": match_like,
}

SCHEME_REGEX_FUNCTION = {
    "sqlite": regex_sqlite,
}


SCHEME_RANDOM_FUNCTION = {
    "mysql": fn.Rand,
    "mysql+pymysql": fn.Rand,
    "sqlite": fn.Random,
    "postgresql": fn.Random,
    "postgresql+psycopg2": fn.Random,
}


SCHEME_ESTIMATOR_FUNCTION = {
    "mysql": mysql_estimate_row_count,
    "mysql+pymysql": mysql_estimate_row_count,
    "sqlite": normal_row_count,
    "postgresql": normal_row_count,
    "postgresql+psycopg2": normal_row_count,
}


PRECONDITION_VALIDATION = {
    "postgresql": validate_postgres_precondition,
    "postgresql+psycopg2": validate_postgres_precondition,
}


_EXTRA_ARGS = {
    "mysql": dict(charset="utf8mb4"),
    "mysql+pymysql": dict(charset="utf8mb4"),
}


def pipes_concat(arg1, arg2, *extra_args):
    """
    Concat function for sqlite, since it doesn't support fn.Concat.

    Concatenates clauses with || characters.
    """
    reduced = arg1.concat(arg2)
    for arg in extra_args:
        reduced = reduced.concat(arg)
    return reduced


def function_concat(arg1, arg2, *extra_args):
    """
    Default implementation of concat which uses fn.Concat().

    Used by all database engines except sqlite.
    """
    return fn.Concat(arg1, arg2, *extra_args)


SCHEME_SPECIALIZED_CONCAT = {
    "sqlite": pipes_concat,
}


def real_for_update(query, skip_locked=False):
    return query.for_update("FOR UPDATE SKIP LOCKED") if skip_locked else query.for_update()


def null_for_update(query, skip_locked=False):
    return query


def delete_instance_filtered(instance, model_class, delete_nullable, skip_transitive_deletes):
    """
    Deletes the DB instance recursively, skipping any models in the skip_transitive_deletes set.

    Callers *must* ensure that any models listed in the skip_transitive_deletes must be capable
    of being directly deleted when the instance is deleted (with automatic sorting handling
    dependency order) - for example, the Manifest and ManifestBlob tables for Repository will
    always refer to the *same* repository when Manifest references ManifestBlob, so we can safely
    skip transitive deletion for the Manifest table.

    Callers *must* catch IntegrityError's raised, as this method will *not* delete the instance
    under a transaction, to avoid locking the database.
    """
    # We need to sort the ops so that models get cleaned in order of their dependencies
    ops = reversed(list(instance.dependencies(delete_nullable)))
    filtered_ops = []

    dependencies = defaultdict(set)

    for query, fk in ops:
        # We only want to skip transitive deletes, which are done using subqueries in the form of
        # DELETE FROM <table> in <subquery>. If an op is not using a subquery, we allow it to be
        # applied directly.
        if fk.model not in skip_transitive_deletes or query.op.lower() != "in":
            filtered_ops.append((query, fk))

        if query.op.lower() == "in":
            dependencies[fk.model.__name__].add(query.rhs.model.__name__)
        elif query.op == "=":
            dependencies[fk.model.__name__].add(model_class.__name__)
        else:
            raise RuntimeError("Unknown operator in recursive repository delete query")

    sorted_models = list(reversed(toposort.toposort_flatten(dependencies)))

    def sorted_model_key(query_fk_tuple):
        cmp_query, cmp_fk = query_fk_tuple
        if cmp_query.op.lower() == "in":
            return -1
        return sorted_models.index(cmp_fk.model.__name__)

    filtered_ops.sort(key=sorted_model_key)

    # NOTE: We do not use a transaction here, as it can be a VERY long transaction, potentially
    # locking up the database. Instead, we expect cleanup code to have run before this point, and
    # if this fails with an IntegrityError, callers are expected to catch and retry.
    for query, fk in filtered_ops:
        _model = fk.model
        if fk.null and not delete_nullable:
            _model.update(**{fk.name: None}).where(query).execute()
        else:
            _model.delete().where(query).execute()

    return instance.delete().where(instance._pk_expr()).execute()


SCHEME_SPECIALIZED_FOR_UPDATE = {
    "sqlite": null_for_update,
}


def real_advisory_xact_lock(lock_id):
    """Acquire a PostgreSQL transaction-scoped advisory lock.

    The lock is automatically released when the transaction ends (commit or rollback).
    Unlike row-level locks (SELECT FOR UPDATE), advisory locks do not block readers
    and do not require locking an actual row.
    """
    db.execute_sql("SELECT pg_advisory_xact_lock(%s)", (lock_id,))


def null_advisory_xact_lock(lock_id):
    """No-op advisory lock for databases that don't support it (e.g. SQLite)."""
    pass


def compute_advisory_lock_id(namespace, key):
    """Compute a deterministic 64-bit signed integer lock ID from a namespace string and
    an integer key. The namespace prevents collisions between different lock use cases.

    Returns a value in the range of a PostgreSQL bigint (-2^63 to 2^63-1).
    """
    h = hashlib.sha256(f"{namespace}:{key}".encode()).digest()
    # Unpack as signed 64-bit integer to match PostgreSQL bigint range
    return struct.unpack(">q", h[:8])[0]


SCHEME_SPECIALIZED_ADVISORY_LOCK = {
    "sqlite": null_advisory_xact_lock,
}


class CallableProxy(Proxy):
    def __call__(self, *args, **kwargs):
        if self.obj is None:
            raise AttributeError("Cannot use uninitialized Proxy.")
        return self.obj(*args, **kwargs)


class RetryOperationalError(object):
    def execute_sql(self, sql, params=None, commit=True):
        """Execute SQL with SQLite-specific retry logic for database locks."""
        # SQLite-specific retry logic with exponential backoff
        if isinstance(self, (SqliteDatabase, PooledSqliteDatabase)):
            return self._execute_sql_sqlite_retry(sql, params, commit)
        else:
            # retain original logic for non-SQLite databases
            return self._execute_sql_original(sql, params, commit)

    def _execute_sql_sqlite_retry(self, sql, params=None, commit=True):
        """SQLite-specific retry logic with exponential backoff for database locks."""
        MAX_RETRIES = 5
        BASE_DELAY = 0.1
        MAX_DELAY = 30.0

        for attempt in range(MAX_RETRIES):
            try:
                return super(RetryOperationalError, self).execute_sql(sql, params, commit)
            except (OperationalError, InterfaceError) as pe:
                if isinstance(pe, InterfaceError) and not str(pe) == "(0, '')":
                    raise

                # Only retry SQLite "database is locked" errors
                if "database is locked" in str(pe) and attempt < MAX_RETRIES - 1:
                    if not self.is_closed():
                        self.close()

                    # Exponential backoff with jitter
                    delay = min(BASE_DELAY * (2**attempt) + uniform(0, 0.1), MAX_DELAY)
                    logger.debug(
                        "SQLite database lock detected, retrying in %.2fs (attempt %d/%d)",
                        delay,
                        attempt + 1,
                        MAX_RETRIES,
                    )
                    time.sleep(delay)
                    continue
                else:
                    # Fall back to original retry logic for non-lock errors
                    return self._execute_sql_original(sql, params, commit)

        # If all retries exhausted, raise the last exception
        raise

    def _execute_sql_original(self, sql, params=None, commit=True):
        """Original retry logic for non-SQLite databases"""
        try:
            cursor = super(RetryOperationalError, self).execute_sql(sql, params, commit)
        except (OperationalError, InterfaceError) as pe:
            if isinstance(pe, InterfaceError) and not str(pe) == "(0, '')":
                # InterfaceError("(0, '')") is raised by PyMySQL after a connection has been idle for longer
                # than the MySQL database's interactive_timeout setting.
                # This can happen on some workers without work to be done for a long time.
                # This causes Peewee to be unable to reuse its stale connection.
                # Instead, the peewee connection needs to be closed, and a new session opened with MySQL.
                # https://github.com/PyMySQL/PyMySQL/blob/main/pymysql/connections.py#L1354
                raise

            if self.in_transaction():
                raise

            if not self.is_closed():
                self.close()

            with __exception_wrapper__:
                cursor = self.cursor()
                cursor.execute(sql, params or ())
                if commit and not self.in_transaction():
                    self.commit()

        return cursor


class CloseForLongOperation(object):
    """
    Helper object which disconnects the database then reconnects after the nested operation
    completes.
    """

    def __init__(self, config_object):
        self.config_object = config_object

    def __enter__(self):
        if self.config_object.get("TESTING") is True:
            return

        close_db_filter(None)

    def __exit__(self, typ, value, traceback):
        # Note: Nothing to do. The next SQL call will reconnect automatically.
        pass


class UseThenDisconnect(object):
    """
    Helper object for conducting work with a database and then tearing it down.
    """

    def __init__(self, config_object):
        self.config_object = config_object

    def __enter__(self):
        pass

    def __exit__(self, typ, value, traceback):
        if self.config_object.get("TESTING") is True:
            return

        close_db_filter(None)


class TupleSelector(object):
    """
    Helper class for selecting tuples from a peewee query and easily accessing them as if they were
    objects.
    """

    class _TupleWrapper(object):
        def __init__(self, data, fields):
            self._data = data
            self._fields = fields

        def get(self, field):
            return self._data[self._fields.index(TupleSelector.tuple_reference_key(field))]

    @classmethod
    def tuple_reference_key(cls, field):
        """
        Returns a string key for referencing a field in a TupleSelector.
        """
        if isinstance(field, Function):
            return field.name + ",".join([cls.tuple_reference_key(arg) for arg in field.arguments])

        if isinstance(field, Field):
            return field.name + ":" + field.model.__name__

        raise Exception("Unknown field type %s in TupleSelector" % field._node_type)

    def __init__(self, query, fields):
        self._query = query.select(*fields).tuples()
        self._fields = [TupleSelector.tuple_reference_key(field) for field in fields]

    def __iter__(self):
        return self._build_iterator()

    def _build_iterator(self):
        for tuple_data in self._query:
            yield TupleSelector._TupleWrapper(tuple_data, self._fields)


db = Proxy()
read_only_config = Proxy()
db_random_func = CallableProxy()
db_match_func = CallableProxy()
db_regex_search = CallableProxy()
db_for_update = CallableProxy()
db_transaction = CallableProxy()
db_disallow_replica_use = CallableProxy()
db_concat_func = CallableProxy()
db_encrypter = Proxy()
db_count_estimator = CallableProxy()
db_advisory_xact_lock = CallableProxy()
ensure_under_transaction = CallableProxy()


def validate_database_url(url, db_kwargs, connect_timeout=5):
    """
    Validates that we can connect to the given database URL, with the given kwargs.

    Raises an exception if the validation fails.
    """
    db_kwargs = db_kwargs.copy()

    try:
        driver = _db_from_url(
            url, db_kwargs, connect_timeout=connect_timeout, allow_retry=False, allow_pooling=False
        )
        driver.connect()
    finally:
        try:
            driver.close()
        except:
            pass


def validate_database_precondition(url, db_kwargs, connect_timeout=5):
    """
    Validates that we can connect to the given database URL and the database meets our precondition.

    Raises an exception if the validation fails.
    """
    db_kwargs = db_kwargs.copy()
    try:
        driver = _db_from_url(
            url, db_kwargs, connect_timeout=connect_timeout, allow_retry=False, allow_pooling=False
        )
        driver.connect()
        pre_condition_check = PRECONDITION_VALIDATION.get(make_url(url).drivername)
        if pre_condition_check:
            pre_condition_check(driver)

    finally:
        try:
            driver.close()
        except:
            pass


def _wrap_for_retry(driver):
    return type("Retrying" + driver.__name__, (RetryOperationalError, driver), {})


class ObservableDatabase(object):
    """Wrapper around Peewee's non-pooled database class for observability."""

    def connect(self, reuse_if_open=False):
        ret = super(ObservableDatabase, self).connect(reuse_if_open)
        db_connect_calls.inc()
        return ret

    def close(self):
        ret = super(ObservableDatabase, self).close()
        db_close_calls.inc()
        return ret


class ObservablePooledDatabase(ObservableDatabase):
    """Wrapper around Peewee's PooledDatabase class for observability."""

    def _connect(self, _retry_count=0):
        """
        Override internal connection method to validate connection availability from the connection pool.
        This acts like SQLAlchemy's pool_pre_ping with exponential backoff for high concurrency.
        """
        # Limit retries to prevent long delays in high-concurrency scenarios
        # With 50+ concurrent requests, we want individual requests to fail faster
        # rather than each one retrying 20+ times
        max_retries = 7
        if _retry_count >= max_retries:
            raise OperationalError(
                f"Unable to obtain healthy connection after {max_retries} attempts"
            )

        try:
            conn = super(ObservablePooledDatabase, self)._connect()
        except MaxConnectionsExceeded:
            # Pool exhausted - wait with exponential backoff before retrying
            # Base delay: 10ms, max delay: 200ms to prevent long waits
            delay = min(0.01 * (2**_retry_count), 0.2)
            # Add jitter to prevent thundering herd (±25% randomization)
            jitter = delay * (0.75 + uniform(0, 0.5))
            logger.debug(
                "Connection pool exhausted (attempt %d/%d), retrying after %.3fs",
                _retry_count + 1,
                max_retries,
                jitter,
            )
            time.sleep(jitter)
            return self._connect(_retry_count=_retry_count + 1)

        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")
            return conn  # Connection is healthy
        except Exception as e:
            # Catch ALL exceptions during liveness check - includes ProtocolViolation,
            # OperationalError, InterfaceError, and any other DB-related errors
            logger.warning(
                "Pooled connection failed liveness check (attempt %d/%d), discarding: %s",
                _retry_count + 1,
                max_retries,
                e,
            )

            # Manually remove from _in_use tracking and close the connection
            try:
                # Remove from pool's _in_use dict to prevent connection leak
                key = self.conn_key(conn)
                self._in_use.pop(key, None)

                # Close the actual connection (bypassing pool return logic)
                super(ObservablePooledDatabase, self)._close(conn, close_conn=True)
            except Exception as ex:
                logger.debug("Error closing stale connection: %s", ex)

            # Small delay before retry to allow other requests to complete
            if _retry_count > 0:
                delay = min(0.01 * _retry_count, 0.05)  # 10-50ms
                time.sleep(delay)

            # Recursively retry - pool will provide another connection (or create new one)
            return self._connect(_retry_count=_retry_count + 1)

    def connect(self, reuse_if_open=False):
        ret = super(ObservablePooledDatabase, self).connect(reuse_if_open)
        db_pooled_connections_in_use.set(len(self._in_use))
        db_pooled_connections_available.set(len(self._connections))
        return ret

    def close(self):
        ret = super(ObservablePooledDatabase, self).close()
        db_pooled_connections_in_use.set(len(self._in_use))
        db_pooled_connections_available.set(len(self._connections))
        return ret


def _db_from_url(
    url,
    db_kwargs,
    connect_timeout=DEFAULT_DB_CONNECT_TIMEOUT,
    allow_pooling=True,
    allow_retry=True,
    is_read_replica=False,
    builder_host_override=None,
):
    parsed_url = make_url(url)

    if parsed_url.host:
        db_kwargs["host"] = parsed_url.host
        service_name = os.getenv("SUPERVISOR_PROCESS_NAME")
        if service_name == "builder" and builder_host_override is not None:
            db_kwargs["host"] = builder_host_override
        logger.info("Setting database host to %s for worker %s", db_kwargs["host"], service_name)
    if parsed_url.port:
        db_kwargs["port"] = parsed_url.port
    if parsed_url.username:
        db_kwargs["user"] = parsed_url.username
    if parsed_url.password:
        db_kwargs["password"] = parsed_url.password

    # Remove threadlocals. It used to be required.
    db_kwargs.pop("threadlocals", None)

    # Note: sqlite does not support connect_timeout.
    if parsed_url.drivername != "sqlite":
        db_kwargs["connect_timeout"] = db_kwargs.get("connect_timeout", connect_timeout)

    drivers = _SCHEME_DRIVERS[parsed_url.drivername]
    driver = drivers.driver
    # Skip connection pooling for SQLite - use single connection
    if (
        allow_pooling
        and os.getenv("DB_CONNECTION_POOLING", "false").lower() == "true"
        and parsed_url.drivername != "sqlite"
    ):
        driver = drivers.pooled_driver
        db_kwargs["stale_timeout"] = db_kwargs.get("stale_timeout", None)
        db_kwargs["max_connections"] = db_kwargs.get("max_connections", None)
        logger.info(
            "Connection pooling enabled for %s; stale timeout: %s; max connection count: %s",
            parsed_url.drivername,
            db_kwargs["stale_timeout"],
            db_kwargs["max_connections"],
        )
    else:
        logger.info("Connection pooling disabled for %s", parsed_url.drivername)
        db_kwargs.pop("stale_timeout", None)
        db_kwargs.pop("timeout", None)
        db_kwargs.pop("max_connections", None)

    for key, value in _EXTRA_ARGS.get(parsed_url.drivername, {}).items():
        if key not in db_kwargs:
            db_kwargs[key] = value

    if allow_retry:
        driver = _wrap_for_retry(driver)

    if issubclass(driver, PooledDatabase):
        driver = type("Observable" + driver.__name__, (ObservablePooledDatabase, driver), {})
    else:
        driver = type("Observable" + driver.__name__, (ObservableDatabase, driver), {})

    driver_autocommit = False
    if db_kwargs.get("_driver_autocommit"):
        assert is_read_replica, "_driver_autocommit can only be set for a read replica"
        driver_autocommit = db_kwargs["_driver_autocommit"]
        db_kwargs.pop("_driver_autocommit", None)

    # For SQLite, configure PRAGMAs using peewee's built-in mechanism.
    # This is applied during _add_conn_hooks() before connect() returns,
    # using the raw cursor, which avoids recursion issues (PROJQUAY-9799).
    if parsed_url.drivername == "sqlite":
        db_kwargs.setdefault("pragmas", {})
        db_kwargs["pragmas"].update(
            {
                "busy_timeout": 10000,
                "journal_mode": "wal",
                "wal_autocheckpoint": 1000,
                "synchronous": "normal",
            }
        )
        logger.info(
            "Configured SQLite PRAGMA settings for database: %s",
            parsed_url.database,
        )

    created = driver(parsed_url.database, **db_kwargs)
    if driver_autocommit:
        created.connect_params["autocommit"] = driver_autocommit

    # Revert the behavior "fixed" in:
    # https://github.com/coleifer/peewee/commit/36bd887ac07647c60dfebe610b34efabec675706
    if parsed_url.drivername.find("mysql") >= 0:
        created.compound_select_parentheses = 0

    return created


def configure(config_object, testing=False):
    logger.debug("Configuring database")
    db_kwargs = dict(config_object["DB_CONNECTION_ARGS"])
    write_db_uri = config_object["DB_URI"]
    allow_pooling = config_object.get("DB_CONNECTION_POOLING", True)
    db.initialize(
        _db_from_url(
            write_db_uri,
            db_kwargs,
            allow_pooling=allow_pooling,
            builder_host_override=config_object.get("BUILDER_DB_HOST_OVERRIDE", None),
        )
    )

    parsed_write_uri = make_url(write_db_uri)
    db_random_func.initialize(SCHEME_RANDOM_FUNCTION[parsed_write_uri.drivername])
    db_match_func.initialize(SCHEME_MATCH_FUNCTION[parsed_write_uri.drivername])
    db_for_update.initialize(
        SCHEME_SPECIALIZED_FOR_UPDATE.get(parsed_write_uri.drivername, real_for_update)
    )
    db_concat_func.initialize(
        SCHEME_SPECIALIZED_CONCAT.get(parsed_write_uri.drivername, function_concat)
    )
    db_advisory_xact_lock.initialize(
        SCHEME_SPECIALIZED_ADVISORY_LOCK.get(parsed_write_uri.drivername, real_advisory_xact_lock)
    )
    db_encrypter.initialize(FieldEncrypter(config_object.get("DATABASE_SECRET_KEY")))
    db_count_estimator.initialize(SCHEME_ESTIMATOR_FUNCTION[parsed_write_uri.drivername])
    db_regex_search.initialize(SCHEME_REGEX_FUNCTION.get(parsed_write_uri.drivername, regex_search))

    read_replicas = config_object.get("DB_READ_REPLICAS", None)
    is_read_only = config_object.get("REGISTRY_STATE", "normal") == "readonly"

    read_replica_dbs = []
    if read_replicas:
        read_replica_dbs = [
            _db_from_url(
                ro_config["DB_URI"],
                ro_config.get("DB_CONNECTION_ARGS", db_kwargs),
                is_read_replica=True,
                allow_pooling=ro_config.get("DB_CONNECTION_POOLING", True),
            )
            for ro_config in read_replicas
        ]

    read_only_config.initialize(ReadOnlyConfig(is_read_only, read_replica_dbs))

    def _db_transaction():
        return config_object["DB_TRANSACTION_FACTORY"](db)

    def _db_disallow_replica_use():
        return disallow_replica_use(db)

    @contextmanager
    def _ensure_under_transaction():
        if not testing and not config_object["TESTING"]:
            if db.transaction_depth() == 0:
                raise Exception("Expected to be under a transaction")

        yield

    db_transaction.initialize(_db_transaction)
    db_disallow_replica_use.initialize(_db_disallow_replica_use)
    ensure_under_transaction.initialize(_ensure_under_transaction)


def random_string_generator(length=16):
    def random_string():
        random = SystemRandom()
        return "".join(
            [random.choice(string.ascii_uppercase + string.digits) for _ in range(length)]
        )

    return random_string


def uuid_generator():
    return str(uuid.uuid4())


get_epoch_timestamp = lambda: int(time.time())
get_epoch_timestamp_ms = lambda: int(time.time() * 1000)


def close_db_filter(_):
    if db.obj is not None and not db.is_closed():
        logger.debug("Disconnecting from database.")
        db.close()

    if read_only_config.obj is not None:
        for read_replica in read_only_config.obj.read_replicas:
            if not read_replica.is_closed():
                logger.debug("Disconnecting from read replica.")
                read_replica.close()


class QuayUserField(ForeignKeyField):
    def __init__(self, allows_robots=False, robot_null_delete=False, *args, **kwargs):
        self.allows_robots = allows_robots
        self.robot_null_delete = robot_null_delete
        if "model" not in kwargs:
            kwargs["model"] = User
        super(QuayUserField, self).__init__(*args, **kwargs)


@lru_cache(maxsize=16)
def _get_enum_field_values(enum_field):
    values = []
    for row in enum_field.rel_model.select():
        key = getattr(row, enum_field.enum_key_field)
        value = getattr(row, "id")
        values.append((key, value))
    return Enum(enum_field.rel_model.__name__, values)


class EnumField(ForeignKeyField):
    """
    Create a cached python Enum from an EnumTable.
    """

    def __init__(self, model, enum_key_field="name", *args, **kwargs):
        """
        model is the EnumTable model-class (see ForeignKeyField) enum_key_field is the field from
        the EnumTable to use as the enum name.
        """
        self.enum_key_field = enum_key_field
        super(EnumField, self).__init__(model, *args, **kwargs)

    @property
    def enum(self):
        """
        Returns a python enun.Enum generated from the associated EnumTable.
        """
        return _get_enum_field_values(self)

    def get_id(self, name):
        """Returns the ForeignKeyId from the name field
        Example:
           >>> Repository.repo_kind.get_id("application")
           2
        """
        try:
            return self.enum[name].value
        except KeyError:
            raise self.rel_model.DoesNotExist

    def get_name(self, value):
        """Returns the name value from the ForeignKeyId
        Example:
           >>> Repository.repo_kind.get_name(2)
           "application"
        """
        try:
            return self.enum(value).name
        except ValueError:
            raise self.rel_model.DoesNotExist


def deprecated_field(field, flag):
    """
    Marks a field as deprecated and removes it from the peewee model if the flag is not set.

    A flag is defined in the active_migration module and will be associated with one or more
    migration phases.
    """
    if ActiveDataMigration.has_flag(flag):
        return field

    return None


class BaseModel(ReadReplicaSupportedModel):
    class Meta:
        database = db
        encrypter = db_encrypter
        read_only_config = read_only_config

    def __getattribute__(self, name):
        """
        Adds _id accessors so that foreign key field IDs can be looked up without making a database
        roundtrip.
        """
        if name.endswith("_id"):
            field_name = name[0 : len(name) - 3]
            if field_name in self._meta.fields:
                return self.__data__.get(field_name)

        return super(BaseModel, self).__getattribute__(name)


class User(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, null=True, index=True)
    username = CharField(unique=True, index=True)
    password_hash = CharField(null=True)
    # Uniqueness is enforced at the DB level via a partial unique index
    # (user_email_unique_non_org) that only applies to non-org users.
    # Peewee cannot express partial indexes, so unique=True is omitted here.
    email = CharField(index=True, default=random_string_generator(length=64))
    verified = BooleanField(default=False)
    stripe_id = CharField(index=True, null=True)
    organization = BooleanField(default=False, index=True)
    robot = BooleanField(default=False, index=True)
    invoice_email = BooleanField(default=False)
    invalid_login_attempts = IntegerField(default=0)
    last_invalid_login = DateTimeField(default=datetime.utcnow)
    removed_tag_expiration_s = BigIntegerField(default=1209600)  # Two weeks
    enabled = BooleanField(default=True)
    invoice_email_address = CharField(null=True, index=True)

    given_name = CharField(null=True)
    family_name = CharField(null=True)
    company = CharField(null=True)
    location = CharField(null=True)

    maximum_queued_builds_count = IntegerField(null=True)
    creation_date = DateTimeField(default=datetime.utcnow, null=True)
    last_accessed = DateTimeField(null=True, index=True)

    def delete_instance(self, recursive=False, delete_nullable=False):
        # If we are deleting a robot account, only execute the subset of queries necessary.
        if self.robot:
            # For all the model dependencies, only delete those that allow robots.
            for query, fk in reversed(list(self.dependencies(search_nullable=True))):
                if isinstance(fk, QuayUserField) and fk.allows_robots:
                    _model = fk.model

                    if fk.robot_null_delete:
                        _model.update(**{fk.name: None}).where(query).execute()
                    else:
                        _model.delete().where(query).execute()

            # Delete the instance itself.
            super(User, self).delete_instance(recursive=False, delete_nullable=False)
        else:
            if not recursive:
                raise RuntimeError("Non-recursive delete on user.")

            # These models don't need to use transitive deletes, because the referenced objects
            # are cleaned up directly in the model.
            skip_transitive_deletes = {
                Repository,
                Team,
                RepositoryBuild,
                ServiceKeyApproval,
                RepositoryBuildTrigger,
                ServiceKey,
                RepositoryPermission,
                TeamMemberInvite,
                Star,
                RepositoryAuthorizedEmail,
                TeamMember,
                PermissionPrototype,
                AccessToken,
                OAuthAccessToken,
                BlobUpload,
                RepositoryNotification,
                OAuthAuthorizationCode,
                RepositoryActionCount,
                TeamSync,
                RepositorySearchScore,
                DeletedNamespace,
                DeletedRepository,
                RepoMirrorRule,
                ManifestSecurityStatus,
                RepoMirrorConfig,
                UploadedBlob,
                QuotaRepositorySize,
                QuotaNamespaceSize,
                QuotaNotificationState,
                NamespaceNotification,
                UserOrganizationQuota,
                QuotaLimits,
                RedHatSubscriptions,
                OrganizationRhSkus,
                NamespaceAutoPrunePolicy,
                AutoPruneTaskStatus,
                RepositoryAutoPrunePolicy,
                NamespaceImmutabilityPolicy,
                RepositoryImmutabilityPolicy,
                OauthAssignedToken,
                TagNotificationSuccess,
                TagPullStatistics,
                ManifestPullStatistics,
                OrgMirrorConfig,
                OrgMirrorRepository,
                OrganizationContactEmail,
            } | v22_classes
            delete_instance_filtered(self, User, delete_nullable, skip_transitive_deletes)


Namespace = User.alias()


class RobotAccountMetadata(BaseModel):
    robot_account = QuayUserField(index=True, allows_robots=True, unique=True)
    description = CharField()
    unstructured_json = JSONField()


class RobotAccountToken(BaseModel):
    robot_account = QuayUserField(index=True, allows_robots=True, unique=True)
    token = EncryptedCharField(default_token_length=64)
    fully_migrated = BooleanField(default=False)


class QuotaTypes(object):
    WARNING = "Warning"
    REJECT = "Reject"


class QuotaType(BaseModel):
    name = CharField()


class UserOrganizationQuota(BaseModel):
    namespace = QuayUserField(index=True, unique=True)
    limit_bytes = BigIntegerField()


class QuotaLimits(BaseModel):
    quota = ForeignKeyField(UserOrganizationQuota)
    quota_type = ForeignKeyField(QuotaType)
    percent_of_limit = IntegerField(default=0)


class DeletedNamespace(BaseModel):
    namespace = QuayUserField(index=True, allows_robots=False, unique=True)
    marked = DateTimeField(default=datetime.now)
    original_username = CharField(index=True)
    original_email = CharField(index=True)
    queue_id = CharField(null=True, index=True)


class UserPromptTypes(object):
    CONFIRM_USERNAME = "confirm_username"
    ENTER_NAME = "enter_name"
    ENTER_COMPANY = "enter_company"


class UserPromptKind(BaseModel):
    name = CharField(index=True)


class UserPrompt(BaseModel):
    user = QuayUserField(allows_robots=False, index=True)
    kind = ForeignKeyField(UserPromptKind)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("user", "kind"), True),)


class TeamRole(BaseModel):
    name = CharField(index=True)


class Team(BaseModel):
    name = CharField(index=True)
    organization = QuayUserField(index=True)
    role = EnumField(TeamRole)
    description = TextField(default="")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # A team name must be unique within an organization
            (("name", "organization"), True),
        )


class TeamMember(BaseModel):
    user = QuayUserField(allows_robots=True, index=True)
    team = ForeignKeyField(Team)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # A user may belong to a team only once
            (("user", "team"), True),
        )


class TeamMemberInvite(BaseModel):
    # Note: Either user OR email will be filled in, but not both.
    user = QuayUserField(index=True, null=True)
    email = CharField(null=True)
    team = ForeignKeyField(Team)
    inviter = ForeignKeyField(User, backref="inviter")
    invite_token = CharField(default=urn_generator(["teaminvite"]))


class LoginService(BaseModel):
    name = CharField(unique=True, index=True)


class TeamSync(BaseModel):
    team = ForeignKeyField(Team, unique=True)

    transaction_id = CharField()
    last_updated = DateTimeField(null=True, index=True)
    service = ForeignKeyField(LoginService)
    config = JSONField()


class FederatedLogin(BaseModel):
    user = QuayUserField(allows_robots=True, index=True)
    service = ForeignKeyField(LoginService)
    service_ident = CharField()
    metadata_json = TextField(default="{}")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on service and the local service id
            (("service", "service_ident"), True),
            # a user may only have one federated login per service
            (("service", "user"), True),
        )


class Visibility(BaseModel):
    name = CharField(index=True, unique=True)


class RepositoryKind(BaseModel):
    name = CharField(index=True, unique=True)


@unique
class RepositoryState(IntEnum):
    """
    Possible states of a repository.

    NORMAL:    Regular repo where all actions are possible
    READ_ONLY: Only read actions, such as pull, are allowed regardless of specific user permissions
    MIRROR:    Equivalent to READ_ONLY except that mirror robot has write permission
    ORG_MIRROR: Equivalent to MIRROR but for repositories created via organization-level mirroring
    MARKED_FOR_DELETION: Indicates the repository has been marked for deletion and should be hidden
                         and un-usable.
    """

    NORMAL = 0
    READ_ONLY = 1
    MIRROR = 2
    MARKED_FOR_DELETION = 3
    ORG_MIRROR = 4


class Repository(BaseModel):
    namespace_user = QuayUserField(null=True)
    name = FullIndexedCharField(match_function=db_match_func)
    visibility = EnumField(Visibility)
    description = FullIndexedTextField(match_function=db_match_func, null=True)
    badge_token = CharField(default=uuid_generator)
    kind = EnumField(RepositoryKind)
    trust_enabled = BooleanField(default=False)
    state = ClientEnumField(RepositoryState, default=RepositoryState.NORMAL)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on namespace and name
            (("namespace_user", "name"), True),
        )

    def delete_instance(self, recursive=False, delete_nullable=False, force=False):
        if not recursive:
            raise RuntimeError("Non-recursive delete on repository.")

        assert force or self.state == RepositoryState.MARKED_FOR_DELETION

        # These models don't need to use transitive deletes, because the referenced objects
        # are cleaned up directly
        skip_transitive_deletes = {
            RepositoryBuild,
            RepositoryBuildTrigger,
            BlobUpload,
            Label,
            RepositorySearchScore,
            RepoMirrorConfig,
            RepoMirrorRule,
            DeletedRepository,
            ManifestSecurityStatus,
            UploadedBlob,
            QuotaNamespaceSize,
            QuotaRepositorySize,
            RepositoryAutoPrunePolicy,
            RepositoryImmutabilityPolicy,
            TagNotificationSuccess,
            TagPullStatistics,
            ManifestPullStatistics,
            OrgMirrorRepository,
        } | v22_classes

        delete_instance_filtered(self, Repository, delete_nullable, skip_transitive_deletes)


class RepositorySearchScore(BaseModel):
    repository = ForeignKeyField(Repository, unique=True)
    score = BigIntegerField(index=True, default=0)
    last_updated = DateTimeField(null=True)


class QuotaNamespaceSize(BaseModel):
    namespace_user = ForeignKeyField(User, unique=True, index=True)
    size_bytes = BigIntegerField(null=False, default=0, index=True)
    backfill_start_ms = BigIntegerField(null=True, index=True)
    backfill_complete = BooleanField(null=False, default=False)


class QuotaRepositorySize(BaseModel):
    repository = ForeignKeyField(Repository, unique=True, index=True)
    size_bytes = BigIntegerField(null=False, default=0, index=True)
    backfill_start_ms = BigIntegerField(null=True)
    backfill_complete = BooleanField(null=False, default=False)


class QuotaRegistrySize(BaseModel):
    size_bytes = BigIntegerField(null=False, default=0)
    running = BooleanField(null=False, default=False)
    queued = BooleanField(null=False, default=False)
    completed_ms = BigIntegerField(null=True)


class DeletedRepository(BaseModel):
    repository = ForeignKeyField(Repository, unique=True)
    marked = DateTimeField(default=datetime.now)
    original_name = CharField(index=True)
    queue_id = CharField(null=True, index=True)


class Star(BaseModel):
    user = ForeignKeyField(User)
    repository = ForeignKeyField(Repository)
    created = DateTimeField(default=datetime.now)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on user and repository
            (("user", "repository"), True),
        )


class Role(BaseModel):
    name = CharField(index=True, unique=True)


class RepositoryPermission(BaseModel):
    team = ForeignKeyField(Team, null=True)
    user = QuayUserField(allows_robots=True, null=True)
    repository = ForeignKeyField(Repository)
    role = ForeignKeyField(Role)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("team", "repository"), True),
            (("user", "repository"), True),
        )


class PermissionPrototype(BaseModel):
    org = QuayUserField(index=True, backref="orgpermissionproto")
    uuid = CharField(default=uuid_generator, index=True)
    activating_user = QuayUserField(
        allows_robots=True, index=True, null=True, backref="userpermissionproto"
    )
    delegate_user = QuayUserField(allows_robots=True, backref="receivingpermission", null=True)
    delegate_team = ForeignKeyField(Team, backref="receivingpermission", null=True)
    role = ForeignKeyField(Role)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("org", "activating_user"), False),)


class AccessTokenKind(BaseModel):
    name = CharField(unique=True, index=True)


class AccessToken(BaseModel):
    friendly_name = CharField(null=True)

    token_name = CharField(default=random_string_generator(length=32), unique=True, index=True)
    token_code = EncryptedCharField(default_token_length=32)

    repository = ForeignKeyField(Repository)
    created = DateTimeField(default=datetime.now)
    role = ForeignKeyField(Role)
    temporary = BooleanField(default=True)
    kind = ForeignKeyField(AccessTokenKind, null=True)

    def get_code(self):
        return self.token_name + self.token_code.decrypt()


class BuildTriggerService(BaseModel):
    name = CharField(index=True, unique=True)


class DisableReason(BaseModel):
    name = CharField(index=True, unique=True)


class RepositoryBuildTrigger(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    service = ForeignKeyField(BuildTriggerService)
    repository = ForeignKeyField(Repository)
    connected_user = QuayUserField()

    secure_auth_token = EncryptedCharField(null=True)
    secure_private_key = EncryptedTextField(null=True)
    fully_migrated = BooleanField(default=False)

    config = TextField(default="{}")
    write_token = ForeignKeyField(AccessToken, null=True)
    pull_robot = QuayUserField(
        allows_robots=True, null=True, backref="triggerpullrobot", robot_null_delete=True
    )

    enabled = BooleanField(default=True)
    disabled_reason = EnumField(DisableReason, null=True)
    disabled_datetime = DateTimeField(default=datetime.utcnow, null=True, index=True)
    successive_failure_count = IntegerField(default=0)
    successive_internal_error_count = IntegerField(default=0)


class EmailConfirmation(BaseModel):
    code = CharField(default=random_string_generator(), unique=True, index=True)
    verification_code = CredentialField(null=True)
    user = QuayUserField()
    pw_reset = BooleanField(default=False)
    new_email = CharField(null=True)
    email_confirm = BooleanField(default=False)
    created = DateTimeField(default=datetime.now)


class ImageStorage(BaseModel):
    uuid = CharField(default=uuid_generator, index=True, unique=True)
    image_size = BigIntegerField(null=True)
    uncompressed_size = BigIntegerField(null=True)
    uploading = BooleanField(default=True, null=True)
    cas_path = BooleanField(default=True)
    content_checksum = CharField(null=True, index=True)


class ImageStorageTransformation(BaseModel):
    name = CharField(index=True, unique=True)


class ImageStorageSignatureKind(BaseModel):
    name = CharField(index=True, unique=True)


class ImageStorageSignature(BaseModel):
    storage = ForeignKeyField(ImageStorage)
    kind = ForeignKeyField(ImageStorageSignatureKind)
    signature = TextField(null=True)
    uploading = BooleanField(default=True, null=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("kind", "storage"), True),)


class ImageStorageDigest(BaseModel):
    """
    ImageStorageDigest holds a verified non-sha256 digest (for example sha512) of the
    bytes behind one ImageStorage row. It is a fact about the bytes and grants no
    visibility; a repository sees a digest through its UploadedBlob or ManifestBlob
    links. It never holds sha256 rows.
    """

    id = BigAutoField()
    # The unique index on (storage, algorithm) starts with this column, so the
    # foreign key gets no index of its own.
    storage = ForeignKeyField(ImageStorage, index=False)
    algorithm = CharField(max_length=16)
    digest = CharField(index=True)
    created = DateTimeField(default=datetime.utcnow)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("storage", "algorithm"), True),)


class ImageStorageLocation(BaseModel):
    name = CharField(unique=True, index=True)


class ImageStoragePlacement(BaseModel):
    storage = ForeignKeyField(ImageStorage)
    location = ForeignKeyField(ImageStorageLocation)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # An image can only be placed in the same place once
            (("storage", "location"), True),
        )


class UserRegion(BaseModel):
    user = QuayUserField(index=True, allows_robots=False)
    location = ForeignKeyField(ImageStorageLocation)

    indexes = ((("user", "location"), True),)


class BUILD_PHASE(object):
    """
    Build phases enum.
    """

    ERROR = "error"
    INTERNAL_ERROR = "internalerror"
    BUILD_SCHEDULED = "build-scheduled"
    UNPACKING = "unpacking"
    PULLING = "pulling"
    BUILDING = "building"
    PUSHING = "pushing"
    WAITING = "waiting"
    COMPLETE = "complete"
    CANCELLED = "cancelled"

    @classmethod
    def is_terminal_phase(cls, phase):
        return (
            phase == cls.COMPLETE
            or phase == cls.ERROR
            or phase == cls.INTERNAL_ERROR
            or phase == cls.CANCELLED
        )


class TRIGGER_DISABLE_REASON(object):
    """
    Build trigger disable reason enum.
    """

    BUILD_FALURES = "successive_build_failures"
    INTERNAL_ERRORS = "successive_build_internal_errors"
    USER_TOGGLED = "user_toggled"


class QueueItem(BaseModel):
    queue_name = CharField(index=True, max_length=1024)
    body = TextField()
    available_after = DateTimeField(default=datetime.utcnow)
    available = BooleanField(default=True)
    processing_expires = DateTimeField(null=True)
    retries_remaining = IntegerField(default=5)
    state_id = CharField(default=uuid_generator, index=True, unique=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        only_save_dirty = True
        indexes = (
            (("processing_expires", "available"), False),
            (("processing_expires", "queue_name", "available"), False),
            (("processing_expires", "available_after", "retries_remaining", "available"), False),
            (
                (
                    "processing_expires",
                    "available_after",
                    "queue_name",
                    "retries_remaining",
                    "available",
                ),
                False,
            ),
        )

    def save(self, *args, **kwargs):
        # Always change the queue item's state ID when we update it.
        self.state_id = str(uuid.uuid4())
        super(QueueItem, self).save(*args, **kwargs)


class RepositoryBuild(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    repository = ForeignKeyField(Repository)
    access_token = ForeignKeyField(AccessToken)
    resource_key = CharField(index=True, null=True)
    job_config = TextField()
    phase = CharField(default=BUILD_PHASE.WAITING)
    started = DateTimeField(default=datetime.now, index=True)
    display_name = CharField()
    trigger = ForeignKeyField(RepositoryBuildTrigger, null=True)
    pull_robot = QuayUserField(
        null=True, backref="buildpullrobot", allows_robots=True, robot_null_delete=True
    )
    logs_archived = BooleanField(default=False, index=True)
    queue_id = CharField(null=True, index=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("repository", "started", "phase"), False),
            (("started", "logs_archived", "phase"), False),
        )


class LogEntryKind(BaseModel):
    name = CharField(index=True, unique=True)


class LogEntry(BaseModel):
    id = BigAutoField()
    kind = ForeignKeyField(LogEntryKind)
    account = IntegerField(index=True, column_name="account_id")
    performer = IntegerField(index=True, null=True, column_name="performer_id")
    repository = IntegerField(index=True, null=True, column_name="repository_id")
    datetime = DateTimeField(default=datetime.now, index=True)
    ip = CharField(null=True)
    metadata_json = TextField(default="{}")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("account", "datetime"), False),
            (("performer", "datetime"), False),
            (("repository", "datetime"), False),
            (("repository", "datetime", "kind"), False),
        )


class LogEntry2(BaseModel):
    """
    TEMP FOR QUAY.IO ONLY.

    DO NOT RELEASE INTO QUAY ENTERPRISE.
    """

    kind = ForeignKeyField(LogEntryKind)
    account = IntegerField(index=True, db_column="account_id")
    performer = IntegerField(index=True, null=True, db_column="performer_id")
    repository = IntegerField(index=True, null=True, db_column="repository_id")
    datetime = DateTimeField(default=datetime.now, index=True)
    ip = CharField(null=True)
    metadata_json = TextField(default="{}")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("account", "datetime"), False),
            (("performer", "datetime"), False),
            (("repository", "datetime"), False),
            (("repository", "datetime", "kind"), False),
        )


class LogEntry3(BaseModel):
    id = BigAutoField()
    kind = IntegerField(db_column="kind_id")
    account = IntegerField(db_column="account_id")
    performer = IntegerField(null=True, db_column="performer_id")
    repository = IntegerField(null=True, db_column="repository_id")
    datetime = DateTimeField(default=datetime.now, index=True)
    ip = CharField(null=True)
    metadata_json = TextField(default="{}")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("account", "datetime"), False),
            (("performer", "datetime"), False),
            (("repository", "datetime", "kind"), False),
        )


class RepositoryActionCount(BaseModel):
    repository = ForeignKeyField(Repository)
    count = IntegerField()
    date = DateField(index=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on repository and date
            (("repository", "date"), True),
        )


class TagPullStatistics(BaseModel):
    repository = ForeignKeyField(Repository)
    tag_name = CharField(max_length=255)
    tag_pull_count = BigIntegerField(default=0)
    last_tag_pull_date = DateTimeField(default=datetime.utcnow)
    current_manifest_digest = CharField(max_length=255, null=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # Composite unique constraint for (repository, tag_name)
            (("repository", "tag_name"), True),
        )


class ManifestPullStatistics(BaseModel):
    repository = ForeignKeyField(Repository)
    manifest_digest = CharField(max_length=255)
    manifest_pull_count = BigIntegerField(default=0)
    last_manifest_pull_date = DateTimeField(default=datetime.utcnow)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # Composite unique constraint for (repository, manifest_digest)
            (("repository", "manifest_digest"), True),
        )


class OAuthApplication(BaseModel):
    client_id = CharField(index=True, default=random_string_generator(length=20))
    secure_client_secret = EncryptedCharField(default_token_length=40, null=True)
    fully_migrated = BooleanField(default=False)

    redirect_uri = CharField()
    application_uri = CharField()
    organization = QuayUserField()

    name = CharField()
    description = TextField(default="")
    avatar_email = CharField(null=True, column_name="gravatar_email")


class OAuthAuthorizationCode(BaseModel):
    application = ForeignKeyField(OAuthApplication)

    code_name = CharField(index=True, unique=True)
    code_credential = CredentialField()

    scope = CharField()
    data = TextField()  # Context for the code, such as the user


class OAuthAccessToken(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    application = ForeignKeyField(OAuthApplication)
    authorized_user = QuayUserField(allows_robots=True)
    scope = CharField()
    display_name = CharField(null=True)
    token_name = CharField(index=True, unique=True)
    token_code = CredentialField()

    token_type = CharField(default="Bearer")
    expires_at = DateTimeField()
    data = TextField()  # This is context for which this token was generated, such as the user

    last_accessed = DateTimeField(null=True)
    created = DateTimeField(null=True, default=datetime.now)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("application", "last_accessed"), False),)


class APIToken(BaseModel):
    """Lifecycle metadata for an opaque, scoped API credential."""

    id = BigAutoField()
    uuid = CharField(default=uuid_generator, index=True, unique=True)
    subject_user = QuayUserField(allows_robots=True, index=True)
    creator = QuayUserField(allows_robots=False, null=True)
    token_name = CharField(index=True, unique=True)
    token_code = CredentialField()
    scope = TextField()
    display_name = CharField(null=True)
    expires_at = DateTimeField()
    revoked_at = DateTimeField(null=True)
    last_accessed = DateTimeField(null=True)
    created = DateTimeField(null=True, default=datetime.now)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("subject_user", "revoked_at", "expires_at"), False),)


class NotificationKind(BaseModel):
    name = CharField(index=True, unique=True)


class Notification(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    kind = ForeignKeyField(NotificationKind)
    target = QuayUserField(index=True, allows_robots=True)
    metadata_json = TextField(default="{}")
    created = DateTimeField(default=datetime.now, index=True)
    dismissed = BooleanField(default=False)
    lookup_path = CharField(null=True, index=True)


class ExternalNotificationEvent(BaseModel):
    name = CharField(index=True, unique=True)


class ExternalNotificationMethod(BaseModel):
    name = CharField(index=True, unique=True)


class RepositoryNotification(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    repository = ForeignKeyField(Repository)
    event = EnumField(ExternalNotificationEvent)
    method = EnumField(ExternalNotificationMethod)
    title = CharField(null=True)
    config_json = TextField()
    event_config_json = TextField(default="{}")
    number_of_failures = IntegerField(default=0)
    last_ran_ms = BigIntegerField(null=True, index=True)


class NamespaceNotification(BaseModel):
    uuid = CharField(default=uuid_generator, index=True)
    namespace = QuayUserField(index=True)
    event = EnumField(ExternalNotificationEvent)
    method = EnumField(ExternalNotificationMethod)
    title = CharField(null=True)
    config_json = TextField()
    event_config_json = TextField(default="{}")
    number_of_failures = IntegerField(default=0)
    last_ran_ms = BigIntegerField(null=True, index=True)


class QuotaNotificationState(BaseModel):
    namespace = QuayUserField(index=True)
    threshold_percent = IntegerField()
    last_notified_at = DateTimeField(null=True)
    cleared = BooleanField(default=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("namespace", "threshold_percent"), True),)


class RepositoryAuthorizedEmail(BaseModel):
    repository = ForeignKeyField(Repository)
    email = CharField()
    code = CharField(default=random_string_generator(), unique=True, index=True)
    confirmed = BooleanField(default=False)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on email and repository
            (("email", "repository"), True),
        )


class UploadedBlob(BaseModel):
    """
    UploadedBlob tracks a recently uploaded blob and prevents it from being GCed
    while within the expiration window.
    """

    id = BigAutoField()
    repository = ForeignKeyField(Repository)
    blob = ForeignKeyField(ImageStorage)
    uploaded_at = DateTimeField(default=datetime.utcnow)
    expires_at = DateTimeField(index=True)
    # Flags for the algorithm the client uploaded or mounted by, as on ManifestBlob:
    # 1 sha256, 2 sha512. Null means sha256 only.
    digest_algorithms = SmallIntegerField(null=True)


class BlobUpload(BaseModel):
    repository = ForeignKeyField(Repository)
    repository_id: int
    uuid = CharField(index=True, unique=True)
    byte_count = BigIntegerField(default=0)
    # TODO(kleesc): Verify that this is backward compatible with resumablehashlib
    sha_state = ResumableSHA256Field(null=True, default=rehash.sha256)
    location = ForeignKeyField(ImageStorageLocation)
    storage_metadata = JSONField(null=True, default={})
    chunk_count = IntegerField(default=0)
    uncompressed_byte_count = BigIntegerField(null=True)
    created = DateTimeField(default=datetime.now, index=True)
    piece_sha_state = ResumableSHA1Field(null=True)
    piece_hashes = Base64BinaryField(null=True)
    # Pickled sha512 hash state. Starts null; there is deliberately no default.
    sha512_state = TextField(null=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # create a unique index on email and repository
            (("repository", "uuid"), True),
        )


class QuayService(BaseModel):
    name = CharField(index=True, unique=True)


class QuayRegion(BaseModel):
    name = CharField(index=True, unique=True)


class QuayRelease(BaseModel):
    service = ForeignKeyField(QuayService)
    version = CharField()
    region = ForeignKeyField(QuayRegion)
    reverted = BooleanField(default=False)
    created = DateTimeField(default=datetime.now, index=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # unique release per region
            (("service", "version", "region"), True),
            # get recent releases
            (("service", "region", "created"), False),
        )


class ServiceKeyApprovalType(Enum):
    SUPERUSER = "Super User API"
    KEY_ROTATION = "Key Rotation"
    AUTOMATIC = "Automatic"


class ServiceKeyApproval(BaseModel):
    approver = QuayUserField(null=True)
    approval_type = CharField(index=True)
    approved_date = DateTimeField(default=datetime.utcnow)
    notes = TextField(default="")


class ServiceKey(BaseModel):
    name = CharField()
    kid = CharField(unique=True, index=True)
    service = CharField(index=True)
    jwk = JSONField()
    metadata = JSONField()
    created_date = DateTimeField(default=datetime.utcnow)
    expiration_date = DateTimeField(null=True)
    rotation_duration = IntegerField(null=True)
    approval = ForeignKeyField(ServiceKeyApproval, null=True)


class MediaType(BaseModel):
    """
    MediaType is an enumeration of the possible formats of various objects in the data model.
    """

    name = CharField(index=True, unique=True)


class Messages(BaseModel):
    content = TextField()
    uuid = CharField(default=uuid_generator, max_length=36, index=True)
    severity = CharField(default="info", index=True)
    media_type = ForeignKeyField(MediaType)


class LabelSourceType(BaseModel):
    """
    LabelSourceType is an enumeration of the possible sources for a label.
    """

    name = CharField(index=True, unique=True)
    mutable = BooleanField(default=False)


class Label(BaseModel):
    """
    Label represents user-facing metadata associated with another entry in the database (e.g. a
    Manifest).
    """

    uuid = CharField(default=uuid_generator, index=True, unique=True)
    key = CharField(index=True)
    value = TextField()
    media_type = EnumField(MediaType)
    source_type = EnumField(LabelSourceType)


class AppSpecificAuthToken(BaseModel):
    """
    AppSpecificAuthToken represents a token generated by a user for use with an external application
    where putting the user's credentials, even encrypted, is deemed too risky.
    """

    user = QuayUserField()
    uuid = CharField(default=uuid_generator, max_length=36, index=True)
    title = CharField()
    token_name = CharField(index=True, unique=True, default=random_string_generator(60))
    token_secret = EncryptedCharField(default_token_length=60)

    created = DateTimeField(default=datetime.now)
    expiration = DateTimeField(null=True)
    last_accessed = DateTimeField(null=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("user", "expiration"), False),)


class Manifest(BaseModel):
    """
    Manifest represents a single manifest under a repository.

    Within a repository, there can only be one manifest with the same digest.
    """

    repository = ForeignKeyField(Repository)
    digest = CharField(index=True)
    media_type = EnumField(MediaType)
    manifest_bytes = TextField()

    config_media_type = CharField(null=True)
    layers_compressed_size = BigIntegerField(null=True)
    subject = CharField(null=True)
    subject_backfilled = BooleanField(default=False, index=True)
    artifact_type = CharField(null=True)
    artifact_type_backfilled = BooleanField(default=False, index=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("repository", "digest"), True),
            (("repository", "media_type"), False),
            (("repository", "config_media_type"), False),
            (("repository", "subject"), False),
            (("repository", "artifact_type"), False),
        )


class TagKind(BaseModel):
    """
    TagKind describes the various kinds of tags that can be found in the registry.
    """

    name = CharField(index=True, unique=True)


class Tag(BaseModel):
    """
    Tag represents a user-facing alias for referencing a Manifest or as an alias to another tag.
    """

    name = CharField()
    repository = ForeignKeyField(Repository)
    repository_id: int
    manifest = ForeignKeyField(Manifest, null=True)
    manifest_id: int
    lifetime_start_ms = BigIntegerField(default=get_epoch_timestamp_ms)
    lifetime_end_ms = BigIntegerField(null=True, index=True)
    immutable = BooleanField(default=False)
    hidden = BooleanField(default=False)
    reversion = BooleanField(default=False)
    tag_kind = EnumField(TagKind)
    linked_tag = ForeignKeyField("self", null=True, backref="tag_parents")

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("repository", "name"), False),
            (("repository", "name", "hidden"), False),
            (("repository", "name", "tag_kind"), False),
            (("repository", "lifetime_start_ms"), False),
            (("repository", "lifetime_end_ms"), False),
            # This unique index prevents deadlocks when concurrently moving and deleting tags
            (("repository", "name", "lifetime_end_ms"), True),
            (("repository", "immutable"), False),
            (("manifest", "immutable"), False),
            (("manifest", "lifetime_end_ms"), False),
        )


class ManifestChild(BaseModel):
    """
    ManifestChild represents a relationship between a manifest and its child manifest(s).

    Multiple manifests can share the same children. Note that since Manifests are stored per-
    repository, the repository here is a bit redundant, but we do so to make cleanup easier.
    """

    repository = ForeignKeyField(Repository)
    manifest = ForeignKeyField(Manifest)
    child_manifest = ForeignKeyField(Manifest)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            (("repository", "manifest"), False),
            (("repository", "child_manifest"), False),
            (("repository", "manifest", "child_manifest"), False),
            (("manifest", "child_manifest"), True),
        )


class ManifestLabel(BaseModel):
    """
    ManifestLabel represents a label applied to a Manifest, within a repository.

    Note that since Manifests are stored per-repository, the repository here is a bit redundant, but
    we do so to make cleanup easier.
    """

    repository = ForeignKeyField(Repository, index=True)
    manifest = ForeignKeyField(Manifest)
    label = ForeignKeyField(Label)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("manifest", "label"), True),)


class ManifestBlob(BaseModel):
    """
    ManifestBlob represents a blob that is used by a manifest.
    """

    repository = ForeignKeyField(Repository, index=True)
    manifest = ForeignKeyField(Manifest)
    blob = ForeignKeyField(ImageStorage)
    # Flags for the algorithms the manifest references this blob by: 1 sha256,
    # 2 sha512. Null means sha256 only.
    digest_algorithms = SmallIntegerField(null=True)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = ((("manifest", "blob"), True),)


@unique
class RepoMirrorRuleType(IntEnum):
    """
    Types of mirroring rules.

    TAG_GLOB_CSV: Comma separated glob values (eg. "7.6,7.6-1.*")
    """

    TAG_GLOB_CSV = 1


class RepoMirrorRule(BaseModel):
    """
    Determines how a given Repository should be mirrored.
    """

    uuid = CharField(default=uuid_generator, max_length=36, index=True)
    repository = ForeignKeyField(Repository, index=True)
    creation_date = DateTimeField(default=datetime.utcnow)

    rule_type = ClientEnumField(RepoMirrorRuleType, default=RepoMirrorRuleType.TAG_GLOB_CSV)
    rule_value = JSONField()

    # Optional associations to allow the generation of a ruleset tree
    left_child = ForeignKeyField("self", null=True, backref="left_child")
    right_child = ForeignKeyField("self", null=True, backref="right_child")


@unique
class RepoMirrorType(IntEnum):
    """
    Types of repository mirrors.
    """

    PULL = 1  # Pull images from the external repo


@unique
class RepoMirrorStatus(IntEnum):
    """
    Possible statuses of repository mirroring.
    """

    CANCEL = -2
    FAIL = -1
    NEVER_RUN = 0
    SUCCESS = 1
    SYNCING = 2
    SYNC_NOW = 3


class RepoMirrorConfig(BaseModel):
    """
    Represents a repository to be mirrored and any additional configuration required to perform the
    mirroring.
    """

    repository = ForeignKeyField(Repository, index=True, unique=True, backref="mirror")
    creation_date = DateTimeField(default=datetime.utcnow)
    is_enabled = BooleanField(default=True)

    # Mirror Configuration
    mirror_type = ClientEnumField(RepoMirrorType, default=RepoMirrorType.PULL)
    internal_robot = QuayUserField(
        allows_robots=True,
        backref="mirrorpullrobot",
    )
    external_reference = CharField()
    external_registry_username = EncryptedCharField(max_length=4096, null=True)
    external_registry_password = EncryptedCharField(max_length=9000, null=True)
    external_registry_config = JSONField(default={})

    # Architecture filter for multi-arch images. JSON array of architecture strings.
    # Empty array or null means mirror all architectures.
    # Example: ["amd64", "arm64"]
    architecture_filter = JSONField(default=[], null=True)

    # Worker Queueing
    sync_interval = IntegerField()  # seconds between syncs
    sync_start_date = DateTimeField(null=True)  # next start time
    sync_expiration_date = DateTimeField(null=True)  # max duration
    sync_retries_remaining = IntegerField(default=3)
    sync_status = ClientEnumField(RepoMirrorStatus, default=RepoMirrorStatus.NEVER_RUN)
    sync_transaction_id = CharField(default=uuid_generator, max_length=36)

    # Tag-Matching Rules
    root_rule = ForeignKeyField(RepoMirrorRule)

    # Skopeo timeout
    skopeo_timeout = BigIntegerField()


# ============================================================================
# Organization-Level Mirroring Models
# ============================================================================


@unique
class SourceRegistryType(IntEnum):
    """
    Types of source registries for organization mirroring.
    """

    HARBOR = 1
    QUAY = 2


@unique
class OrgMirrorStatus(IntEnum):
    """
    Possible statuses of organization-level mirroring.
    Same values as RepoMirrorStatus for consistency.
    """

    CANCEL = -2
    FAIL = -1
    NEVER_RUN = 0
    SUCCESS = 1
    SYNCING = 2
    SYNC_NOW = 3


@unique
class OrgMirrorRepoStatus(IntEnum):
    """
    Possible statuses of individual repositories discovered by organization mirroring.
    Same values as RepoMirrorStatus for consistency, plus SKIP for deactivated repos.
    """

    CANCEL = -2  # Sync cancelled
    FAIL = -1  # Sync failed
    NEVER_RUN = 0  # Discovered but never synced
    SUCCESS = 1  # Last sync succeeded
    SYNCING = 2  # Currently syncing
    SYNC_NOW = 3  # Priority sync requested
    SKIP = 4  # Repo no longer in source or excluded by filters


class OrgMirrorConfig(BaseModel):
    """
    Represents an organization-level mirror configuration that syncs all repositories
    from a source namespace to a target Quay organization.
    """

    # One config per organization (unique constraint)
    organization = QuayUserField(allows_robots=False, null=False, index=True, unique=True)
    creation_date = DateTimeField(default=datetime.utcnow)
    is_enabled = BooleanField(default=True)

    # Mirror type (supports PULL only)
    mirror_type = ClientEnumField(RepoMirrorType, default=RepoMirrorType.PULL)

    # External registry configuration
    external_registry_type = ClientEnumField(SourceRegistryType)
    external_registry_url = CharField(max_length=2048)  # e.g., "https://harbor.example.com"
    external_namespace = CharField(max_length=255)  # e.g., "my-project" for Harbor

    # Credentials for external registry
    external_registry_username = EncryptedCharField(max_length=4096, null=True)
    external_registry_password = EncryptedCharField(max_length=9000, null=True)
    external_registry_config = JSONField(default={})  # TLS settings, proxy, etc.

    # Robot account for creating repos and pushing images in target org
    internal_robot = QuayUserField(allows_robots=True, backref="orgmirrorpullrobot")

    # Repository filtering - list of glob patterns (e.g., ["ubuntu", "debian*"])
    # Empty list means mirror all repositories
    repository_filters = JSONField(default=[])

    # Architecture filtering - list of architectures (e.g., ["amd64", "arm64"])
    # Empty list means mirror all architectures
    architecture_filter = JSONField(default=[])

    # Visibility for created repositories
    visibility = EnumField(Visibility)

    # If True, delete mirror repos when they no longer exist in source
    # Default False: stale repos remain in mirror
    delete_stale_repos = BooleanField(default=False)

    # Worker scheduling
    sync_interval = IntegerField()  # seconds between syncs
    sync_start_date = DateTimeField(null=True)  # next scheduled sync
    sync_expiration_date = DateTimeField(null=True)  # max duration for current sync
    sync_retries_remaining = IntegerField(default=3)
    sync_status = ClientEnumField(OrgMirrorStatus, default=OrgMirrorStatus.NEVER_RUN)
    sync_transaction_id = CharField(default=uuid_generator, max_length=36)

    # Skopeo timeout for individual image syncs
    skopeo_timeout = BigIntegerField(default=300)


class OrgMirrorRepository(BaseModel):
    """
    Tracks individual repositories discovered by organization-level mirroring.
    """

    org_mirror_config = ForeignKeyField(OrgMirrorConfig, backref="discovered_repos")
    repository_name = CharField(max_length=255)  # Name without namespace prefix

    # Link to created Quay repository (null until created)
    repository = ForeignKeyField(Repository, null=True, backref="org_mirror_entry")

    # Discovery and sync tracking
    discovery_date = DateTimeField(default=datetime.utcnow)
    sync_status = ClientEnumField(OrgMirrorRepoStatus, default=OrgMirrorRepoStatus.NEVER_RUN)
    sync_start_date = DateTimeField(null=True)
    sync_expiration_date = DateTimeField(null=True)
    sync_retries_remaining = IntegerField(default=3)  # Retry attempts for failed syncs
    sync_transaction_id = CharField(default=uuid_generator, max_length=36)
    last_sync_date = DateTimeField(null=True)
    status_message = TextField(null=True)  # Error message or skip reason

    creation_date = DateTimeField(default=datetime.utcnow)

    class Meta:
        database = db
        read_only_config = read_only_config
        indexes = (
            # Repository name must be unique within an org mirror config
            (("org_mirror_config", "repository_name"), True),
            # Composite index for efficient status counting per org mirror config
            (("org_mirror_config", "sync_status"), False),
        )


class OrganizationContactEmail(BaseModel):
    organization = QuayUserField(index=True, allows_robots=False, unique=True)
    contact_email = CharField(null=True, index=True)

    class Meta:
        database = db
        read_only_config = read_only_config


@unique
class IndexStatus(IntEnum):
    """
    Possible statuses of manifest security scan progress.
    """

    SCAN_RETRIES_EXHAUSTED = -4
    MANIFEST_LAYER_TOO_LARGE = -3
    MANIFEST_UNSUPPORTED = -2
    FAILED = -1
    PENDING = 0
    IN_PROGRESS = 1
    COMPLETED = 2


@unique
class IndexerVersion(IntEnum):
    """
    Possible versions of security indexers.
    """

    V2 = 2
    V4 = 4


class ManifestSecurityStatus(BaseModel):
    """
    Represents the security scan status for a particular container image manifest.

    Intended to replace the `security_indexed` and `security_indexed_engine` fields
    on the `Image` model.
    """

    manifest = ForeignKeyField(Manifest, unique=True)
    repository = ForeignKeyField(Repository)
    index_status = ClientEnumField(IndexStatus)
    error_json = JSONField(default={})
    last_indexed = DateTimeField(default=datetime.utcnow, index=True)
    indexer_hash = CharField(max_length=128, index=True)
    indexer_version = ClientEnumField(IndexerVersion)
    metadata_json = JSONField(default={})


class ProxyCacheConfig(BaseModel):
    """
    Represents the configuration for an organization of type proxy cache
    """

    organization = ForeignKeyField(User)
    creation_date = DateTimeField(default=datetime.utcnow)
    # upstream_registry is the images prefix of the cached registry
    # i.e quay.io/myorg; docker.io
    upstream_registry = CharField(max_length=270)
    upstream_registry_username = EncryptedCharField(max_length=4096, null=True)
    upstream_registry_password = EncryptedCharField(max_length=4096, null=True)
    expiration_s = IntegerField(default=DEFAULT_PROXY_CACHE_EXPIRATION)
    insecure = BooleanField(default=False)

    @property
    def upstream_registry_namespace(self) -> str | None:
        parts = self.upstream_registry.split("/", 1)
        if len(parts) == 1:
            return None
        return parts[-1]

    @property
    def upstream_registry_hostname(self) -> str:
        parts = self.upstream_registry.split("/", 1)
        return parts[0]


class RedHatSubscriptions(BaseModel):
    """
    Represents store for users' RH account numbers
    """

    user_id = ForeignKeyField(User, backref="account_number")
    account_number = IntegerField(unique=True)


class OrganizationRhSkus(BaseModel):
    """
    Represents sku to org binding for
    RH subscriptions
    """

    subscription_id = IntegerField(index=True)
    user_id = ForeignKeyField(User, backref="org_bound_subscription")
    org_id = ForeignKeyField(User, backref="subscription")
    quantity = IntegerField(index=True, null=True)

    indexes = (
        (("subscription_id", "org_id"), True),
        (("subscription_id", "org_id", "user_id"), True),
    )


class NamespaceAutoPrunePolicy(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, index=True, null=False)
    namespace = QuayUserField(index=True, null=False)
    policy = JSONField(null=False, default={})


class AutoPruneTaskStatus(BaseModel):
    namespace = QuayUserField(index=True, null=False)
    last_ran_ms = BigIntegerField(null=True, index=True)
    status = TextField(null=True)


class RepositoryAutoPrunePolicy(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, index=True, null=False)
    repository = ForeignKeyField(Repository, index=True, null=False)
    namespace = QuayUserField(index=True, null=False)
    policy = JSONField(null=False, default={})


class NamespaceImmutabilityPolicy(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, index=True, unique=True, null=False)
    namespace = QuayUserField(index=True, null=False)
    policy = JSONField(null=False, default={})


class RepositoryImmutabilityPolicy(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, index=True, unique=True, null=False)
    repository = ForeignKeyField(Repository, index=True, null=False)
    namespace = QuayUserField(index=True, null=False)
    policy = JSONField(null=False, default={})


class OauthAssignedToken(BaseModel):
    uuid = CharField(default=uuid_generator, max_length=36, index=True, unique=True, null=False)
    assigned_user = QuayUserField(index=True, unique=False, null=False)
    application = ForeignKeyField(OAuthApplication, index=True, null=False, unique=False)
    redirect_uri = CharField(max_length=255, null=True)
    scope = CharField(max_length=255, null=False)
    response_type = CharField(max_length=255, null=True)

    class Meta:
        database = db
        read_only_config = read_only_config


class TagNotificationSuccess(BaseModel):
    notification = ForeignKeyField(RepositoryNotification, index=True, null=False)
    tag = ForeignKeyField(Tag, index=True, null=False)
    method = ForeignKeyField(ExternalNotificationMethod, null=False)


# Defines a map from full-length index names to the legacy names used in our code
# to meet length restrictions.
LEGACY_INDEX_MAP = {
    "derivedstorageforimage_source_image_id_transformation_id_uniqueness_hash": "uniqueness_hash",
    "queueitem_processing_expires_available_after_queue_name_retries_remaining_available": "queueitem_pe_aafter_qname_rremaining_available",
    "queueitem_processing_expires_available_after_retries_remaining_available": "queueitem_pexpires_aafter_rremaining_available",
}


v22_classes = set([Manifest, ManifestLabel, ManifestBlob, TagKind, ManifestChild, Tag])

is_model = lambda x: inspect.isclass(x) and issubclass(x, BaseModel) and x is not BaseModel
all_models = [model[1] for model in inspect.getmembers(sys.modules[__name__], is_model)]
