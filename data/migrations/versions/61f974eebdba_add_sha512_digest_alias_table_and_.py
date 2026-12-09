"""add sha512 digest alias table and columns

Revision ID: 61f974eebdba
Revises: 78f840600e4c
Create Date: 2026-12-08 18:45:03.122080

Adds the schema for sha512 digest support. Nothing reads or writes it yet; the
feature code that uses it ships in a later release.

1. New table `imagestoragedigest`: verified non-sha256 digests of the bytes behind
   one `imagestorage` row. Plain foreign key to `imagestorage` with no ON DELETE
   action, a unique index on (storage_id, algorithm) and a non-unique index on digest.
2. `uploadedblob.digest_algorithms`: nullable smallint of flags (1 sha256, 2 sha512),
   the same meaning as on `manifestblob`.
3. `manifestblob.digest_algorithms`: nullable smallint of flags (1 sha256, 2 sha512).
4. `blobupload.sha512_state`: nullable text.

Every new column is nullable with no server default, so no existing row changes,
and null keeps today's meaning (sha256).

Mechanics: each table's DDL runs in its own autocommit block, so a lock on one
table never holds locks taken on another. Each step checks the inspector first
and skips work already done, so a run that failed partway can be repeated. Each
statement runs under a short lock timeout and is retried a few times after a lock
timeout before the migration fails. When several pods run the migration at once, a
step that another pod finished first ("already exists" or "does not exist") counts as
done. A column change that rebuilds the table (MySQL before 8.0.12 for an add, before
8.0.29 for a drop, and MariaDB) is not retried after a lock timeout, because a retry
would redo the whole rebuild; it waits longer for its lock instead. On MySQL 8.0.12 and later the column adds use
ALGORITHM=INSTANT, which fails instead of falling back to a table rebuild. On older
MySQL (such as 5.7) and on MariaDB the adds are plain and can rebuild the table,
which can take a long time on large installs.

WARNING on downgrade:

1. Downgrade drops `imagestoragedigest` and every new column. Manifest rows pushed
   by a sha512 digest stay. A release without sha512 support serves those rows by
   their sha512 digest without the flag-off rule (spec CON-9).
2. Blobs pushed only by sha512 stop being servable by their sha512 digest, so
   images whose manifests list sha512 layers can no longer be pulled. Their links
   then read as sha256 links, so those blobs become servable by their sha256, a
   name no client gave the repository (accepted, spec D43).
3. The downgrade refuses to run, and changes nothing, while any imagestoragedigest
   row exists, because it would expose sha512-only blobs under their sha256 (spec
   D44). Set QUAY_MIGRATION_FORCE_SHA512_DOWNGRADE=true to run it anyway, after
   deciding that exposure is acceptable. Migration test runs (TEST_MIGRATE) skip the
   check, because they seed an alias row.
4. An application rollback to a release before this migration while alias rows
   exist must run this downgrade first, with the newer image and the override above. Older garbage
   collection does not delete alias rows, and the foreign key would make it fail on
   every storage row that has one.
5. On MySQL before 8.0.29 dropping the columns rebuilds the tables, so a downgrade
   there can take as long as an upgrade on an older engine.
"""

# revision identifiers, used by Alembic.
revision = "61f974eebdba"
down_revision = "78f840600e4c"

import logging
import os
import time
from contextlib import contextmanager

import sqlalchemy as sa

logger = logging.getLogger(__name__)

# Lock timeout for each DDL statement, and how often a statement is retried after it
# times out waiting for a lock. Module-level so tests can shorten them.
LOCK_TIMEOUT_SECONDS = 5
LOCK_RETRIES = 5
LOCK_RETRY_PAUSE_SECONDS = 10

# A column change that rebuilds the table takes an exclusive lock again when it
# finishes. It waits this long for that lock, and is not retried, because a retry
# would redo the whole rebuild.
REBUILD_LOCK_TIMEOUT_SECONDS = 30

_PG_LOCK_NOT_AVAILABLE = "55P03"
_MYSQL_LOCK_WAIT_TIMEOUT = 1205

# Errors that mean a concurrent run already did this step: the object already exists
# (upgrade) or is already gone (downgrade). The step re-checks the schema and skips.
_PG_ALREADY_DONE = {
    "42P07",  # duplicate_table (also duplicate index name)
    "42701",  # duplicate_column
    "42710",  # duplicate_object (constraint)
    "23505",  # unique_violation on the catalog, from concurrent CREATE TABLE
    "42P01",  # undefined_table
    "42703",  # undefined_column
    "42704",  # undefined_object (index)
}
_MYSQL_ALREADY_DONE = {
    1050,  # ER_TABLE_EXISTS_ERROR
    1060,  # ER_DUP_FIELDNAME
    1061,  # ER_DUP_KEYNAME
    1051,  # ER_BAD_TABLE_ERROR
    1091,  # ER_CANT_DROP_FIELD_OR_KEY
}

_ALIAS_TABLE = "imagestoragedigest"

# Set to "true" to run the downgrade while alias rows exist (spec D44).
FORCE_DOWNGRADE_ENV = "QUAY_MIGRATION_FORCE_SHA512_DOWNGRADE"


class AliasRowsExistError(Exception):
    """
    Raised when the downgrade would drop existing sha512 aliases without the override.
    """

# Columns added to existing tables, in the order the steps run: (name, type). Every
# one is nullable with no server default.
_NEW_COLUMNS = [
    ("uploadedblob", [("digest_algorithms", sa.SmallInteger())]),
    ("manifestblob", [("digest_algorithms", sa.SmallInteger())]),
    ("blobupload", [("sha512_state", sa.Text())]),
]


def _error_codes(exc):
    """
    Returns the PostgreSQL SQLSTATE and the MySQL error number of a DBAPI error.
    """
    orig = getattr(exc, "orig", None)
    if orig is None:
        return None, None

    args = getattr(orig, "args", None)
    mysql_code = args[0] if args and isinstance(args[0], int) else None
    return getattr(orig, "pgcode", None), mysql_code


def _is_lock_timeout(exc):
    """
    Returns whether the error is a lock wait timeout on PostgreSQL, MySQL or MariaDB.
    """
    pgcode, mysql_code = _error_codes(exc)
    return pgcode == _PG_LOCK_NOT_AVAILABLE or mysql_code == _MYSQL_LOCK_WAIT_TIMEOUT


def _is_already_done(exc):
    """
    Returns whether the error means a concurrent run already did this step.
    """
    pgcode, mysql_code = _error_codes(exc)
    return pgcode in _PG_ALREADY_DONE or mysql_code in _MYSQL_ALREADY_DONE


@contextmanager
def _lock_timeout(bind, seconds):
    """
    Sets a lock timeout of `seconds` on the session for the statements in the block,
    and restores the previous value afterwards.

    SET LOCAL has no effect inside an autocommit block, so the session value is set.
    """
    dialect = bind.dialect.name
    if dialect == "postgresql":
        bind.execute(sa.text("SET lock_timeout = '%ds'" % seconds))
        try:
            yield
        finally:
            bind.execute(sa.text("RESET lock_timeout"))
    elif dialect == "mysql":
        previous = bind.execute(sa.text("SELECT @@SESSION.lock_wait_timeout")).scalar()
        bind.execute(sa.text("SET SESSION lock_wait_timeout = %d" % seconds))
        try:
            yield
        finally:
            bind.execute(sa.text("SET SESSION lock_wait_timeout = %d" % int(previous)))
    else:
        yield


@contextmanager
def _table_block(op):
    """
    Runs one table's DDL in its own autocommit block, which commits any earlier work
    in this revision. SQLite (tests only) runs the DDL as is.
    """
    if op.get_bind().dialect.name == "sqlite":
        yield
    else:
        with op.get_context().autocommit_block():
            yield


def _with_retries(op, description, step, rebuilds=False):
    """
    Runs `step` in its own autocommit block under a short lock timeout. A lock timeout
    is retried up to LOCK_RETRIES times, with a pause, before it is raised. An error
    that means a concurrent run already did the step is retried at once, up to the same
    limit. `step` checks the current schema itself, so a retry skips work already done.

    With `rebuilds`, the step rebuilds the table: it waits REBUILD_LOCK_TIMEOUT_SECONDS
    for its locks and a lock timeout is raised at once, because a retry would redo the
    whole rebuild.
    """
    seconds = REBUILD_LOCK_TIMEOUT_SECONDS if rebuilds else LOCK_TIMEOUT_SECONDS
    attempt = 0
    while True:
        attempt += 1
        try:
            with _table_block(op):
                bind = op.get_bind()
                with _lock_timeout(bind, seconds):
                    step(bind)
            return
        except sa.exc.DBAPIError as exc:
            if attempt > LOCK_RETRIES:
                raise

            if _is_already_done(exc):
                logger.warning(
                    "%s was changed by a concurrent run (attempt %d); checking again",
                    description,
                    attempt,
                )
                continue

            if not _is_lock_timeout(exc) or rebuilds:
                raise

            logger.warning(
                "Lock timeout on %s (attempt %d of %d); retrying in %ss",
                description,
                attempt,
                LOCK_RETRIES + 1,
                LOCK_RETRY_PAUSE_SECONDS,
            )
            time.sleep(LOCK_RETRY_PAUSE_SECONDS)


def _supports_instant_add(bind):
    """
    Returns whether the server is MySQL 8.0.12 or later, which can add a column with
    ALGORITHM=INSTANT. MariaDB also uses the mysql dialect and is excluded.
    """
    dialect = bind.dialect
    if dialect.name != "mysql" or getattr(dialect, "is_mariadb", False):
        return False

    version = dialect.server_version_info or ()
    return tuple(version[:3]) >= (8, 0, 12)


def _rebuilds_on_add(bind):
    """
    Returns whether adding a nullable column rebuilds the table: MySQL before 8.0.12,
    and MariaDB, which this migration gives a plain add (spec D1, D47).
    """
    return bind.dialect.name == "mysql" and not _supports_instant_add(bind)


def _rebuilds_on_drop(bind):
    """
    Returns whether dropping a column rebuilds the table: MySQL before 8.0.29, and
    MariaDB.
    """
    dialect = bind.dialect
    if dialect.name != "mysql":
        return False
    if getattr(dialect, "is_mariadb", False):
        return True
    version = dialect.server_version_info or ()
    return tuple(version[:3]) < (8, 0, 29)


def _table_names(bind):
    return set(sa.inspect(bind).get_table_names())


def _index_names(bind, table_name):
    return {index["name"] for index in sa.inspect(bind).get_indexes(table_name)}


def _column_names(bind, table_name):
    return {column["name"] for column in sa.inspect(bind).get_columns(table_name)}


def _create_alias_table(op, bind):
    if _ALIAS_TABLE not in _table_names(bind):
        # Adding the foreign key takes a SHARE ROW EXCLUSIVE lock on imagestorage on
        # PostgreSQL, so this runs under the lock timeout like the column adds.
        op.create_table(
            _ALIAS_TABLE,
            sa.Column("id", sa.BigInteger().with_variant(sa.Integer, "sqlite"), nullable=False),
            sa.Column("storage_id", sa.Integer(), nullable=False),
            sa.Column("algorithm", sa.String(length=16), nullable=False),
            sa.Column("digest", sa.String(length=255), nullable=False),
            sa.Column("created", sa.DateTime(), nullable=False),
            sa.ForeignKeyConstraint(
                ["storage_id"],
                ["imagestorage.id"],
                name=op.f("fk_imagestoragedigest_storage_id_imagestorage"),
            ),
            sa.PrimaryKeyConstraint("id", name=op.f("pk_imagestoragedigest")),
        )

    indexes = _index_names(bind, _ALIAS_TABLE)
    if "imagestoragedigest_storage_id_algorithm" not in indexes:
        op.create_index(
            "imagestoragedigest_storage_id_algorithm",
            _ALIAS_TABLE,
            ["storage_id", "algorithm"],
            unique=True,
        )
    if "imagestoragedigest_digest" not in indexes:
        op.create_index("imagestoragedigest_digest", _ALIAS_TABLE, ["digest"], unique=False)


def _add_columns(op, bind, table_name, columns):
    existing = _column_names(bind, table_name)
    missing = [(name, type_) for name, type_ in columns if name not in existing]
    if not missing:
        return

    if _supports_instant_add(bind):
        # Alembic's add_column cannot request an algorithm. With ALGORITHM=INSTANT
        # MySQL fails the statement instead of rebuilding the table.
        clauses = [
            "ADD COLUMN %s %s NULL" % (name, type_.compile(dialect=bind.dialect))
            for name, type_ in missing
        ]
        op.execute(
            sa.text("ALTER TABLE %s %s, ALGORITHM=INSTANT" % (table_name, ", ".join(clauses)))
        )
        return

    for name, type_ in missing:
        op.add_column(table_name, sa.Column(name, type_, nullable=True))


def _drop_columns(op, bind, table_name, columns):
    existing = _column_names(bind, table_name)
    present = [name for name, _ in columns if name in existing]
    if not present:
        return

    if bind.dialect.name == "sqlite":
        # Older SQLite has no DROP COLUMN; batch mode recreates the table.
        with op.batch_alter_table(table_name) as batch_op:
            for name in present:
                batch_op.drop_column(name)
        return

    for name in present:
        op.drop_column(table_name, name)


def upgrade(op, tables, tester):
    created_alias_table = _ALIAS_TABLE not in _table_names(op.get_bind())

    _with_retries(op, _ALIAS_TABLE, lambda bind: _create_alias_table(op, bind))

    rebuilds = _rebuilds_on_add(op.get_bind())
    for table_name, columns in _NEW_COLUMNS:
        _with_retries(
            op,
            table_name,
            lambda bind, table_name=table_name, columns=columns: _add_columns(
                op, bind, table_name, columns
            ),
            rebuilds=rebuilds,
        )

    # ### population of test data ### #
    # Test runs only (TEST_MIGRATE). Production rows keep null in the new columns.
    tester.populate_column(
        "uploadedblob", "digest_algorithms", tester.TestDataType.Constant(2)
    )
    tester.populate_column(
        "manifestblob", "digest_algorithms", tester.TestDataType.Constant(3)
    )
    tester.populate_column("blobupload", "sha512_state", tester.TestDataType.String)
    if created_alias_table:
        tester.populate_table(
            _ALIAS_TABLE,
            [
                ("storage_id", tester.TestDataType.Foreign("imagestorage")),
                ("algorithm", tester.TestDataType.Constant("sha512")),
                ("digest", tester.TestDataType.String),
                ("created", tester.TestDataType.DateTime),
            ],
        )
    # ### end population of test data ### #


def _check_no_alias_rows(bind, tester):
    """
    Refuses the downgrade while alias rows exist (spec D44). Dropping the link columns
    would make every sha512-only link read as a sha256 link, so repositories would serve
    names no client gave them.
    """
    if tester.is_testing() or os.environ.get(FORCE_DOWNGRADE_ENV, "") == "true":
        return

    if _ALIAS_TABLE not in _table_names(bind):
        return

    has_rows = bind.execute(sa.text("SELECT 1 FROM %s LIMIT 1" % _ALIAS_TABLE)).first()
    if has_rows is not None:
        raise AliasRowsExistError(
            "Refusing to downgrade: %s has rows, and dropping it would expose sha512-only "
            "blobs under their sha256. Set %s=true to downgrade anyway."
            % (_ALIAS_TABLE, FORCE_DOWNGRADE_ENV)
        )


def downgrade(op, tables, tester):
    _check_no_alias_rows(op.get_bind(), tester)

    rebuilds = _rebuilds_on_drop(op.get_bind())
    for table_name, columns in reversed(_NEW_COLUMNS):
        _with_retries(
            op,
            table_name,
            lambda bind, table_name=table_name, columns=columns: _drop_columns(
                op, bind, table_name, columns
            ),
            rebuilds=rebuilds,
        )

    def drop_alias_table(bind):
        if _ALIAS_TABLE in _table_names(bind):
            op.drop_table(_ALIAS_TABLE)

    _with_retries(op, _ALIAS_TABLE, drop_alias_table)
