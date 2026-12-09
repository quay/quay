"""
Tests for migration 61f974eebdba, which adds the sha512 digest alias table and the
nullable link columns.
"""

import importlib
import os
import uuid
from contextlib import contextmanager

import pytest
import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations
from peewee import SqliteDatabase

from data.database import (
    LEGACY_INDEX_MAP,
    BlobUpload,
    ImageStorage,
    ImageStorageDigest,
    ManifestBlob,
    UploadedBlob,
    all_models,
)
from data.migrations.tester import NoopTester
from data.model.sqlalchemybridge import gen_sqlalchemy_metadata

# The module name starts with a digit, so it cannot be imported with a plain import.
migration = importlib.import_module(
    "data.migrations.versions.61f974eebdba_add_sha512_digest_alias_table_and_"
)

NEW_COLUMNS = {
    "uploadedblob": {"digest_algorithms"},
    "manifestblob": {"digest_algorithms"},
    "blobupload": {"sha512_state"},
}

ALIAS_INDEXES = {
    "imagestoragedigest_storage_id_algorithm": (["storage_id", "algorithm"], True),
    "imagestoragedigest_digest": (["digest"], False),
}

DDL_PREFIXES = ("CREATE", "ALTER", "DROP")


def _base_metadata():
    """
    The tables the migration touches, as they are before it runs.
    """
    metadata = sa.MetaData()
    sa.Table(
        "imagestorage",
        metadata,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("content_checksum", sa.String(255), nullable=True),
    )
    sa.Table(
        "uploadedblob",
        metadata,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("blob_id", sa.Integer(), sa.ForeignKey("imagestorage.id"), nullable=False),
    )
    sa.Table(
        "manifestblob",
        metadata,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("manifest_id", sa.Integer(), nullable=False),
        sa.Column("blob_id", sa.Integer(), sa.ForeignKey("imagestorage.id"), nullable=False),
    )
    sa.Table(
        "blobupload",
        metadata,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("byte_count", sa.BigInteger(), nullable=False),
        sa.Column("sha_state", sa.Text(), nullable=True),
    )
    return metadata


def _seed(connection):
    connection.execute(
        sa.text("INSERT INTO imagestorage (id, content_checksum) VALUES (1, 'sha256:abc')")
    )
    connection.execute(sa.text("INSERT INTO uploadedblob (id, blob_id) VALUES (1, 1)"))
    connection.execute(
        sa.text("INSERT INTO manifestblob (id, manifest_id, blob_id) VALUES (1, 7, 1)")
    )
    connection.execute(
        sa.text("INSERT INTO blobupload (id, byte_count, sha_state) VALUES (1, 42, 'state')")
    )


def _operations(connection):
    context = MigrationContext.configure(connection, opts={"render_as_batch": True})
    return Operations(context)


def _columns(connection, table_name):
    return {column["name"]: column for column in sa.inspect(connection).get_columns(table_name)}


def _indexes(connection, table_name):
    return {
        index["name"]: (list(index["column_names"]), bool(index["unique"]))
        for index in sa.inspect(connection).get_indexes(table_name)
    }


@contextmanager
def _capture_ddl(connection):
    statements = []

    def before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
        if statement.lstrip().upper().startswith(DDL_PREFIXES):
            statements.append(statement)

    engine = connection.engine
    sa.event.listen(engine, "before_cursor_execute", before_cursor_execute)
    try:
        yield statements
    finally:
        sa.event.remove(engine, "before_cursor_execute", before_cursor_execute)


def _assert_upgraded(connection):
    assert "imagestoragedigest" in sa.inspect(connection).get_table_names()
    for table_name, column_names in NEW_COLUMNS.items():
        columns = _columns(connection, table_name)
        for column_name in column_names:
            assert column_name in columns
            assert columns[column_name]["nullable"] is True
            assert columns[column_name]["default"] is None


def _assert_downgraded(connection):
    assert "imagestoragedigest" not in sa.inspect(connection).get_table_names()
    for table_name, column_names in NEW_COLUMNS.items():
        assert not column_names & set(_columns(connection, table_name))


@pytest.fixture()
def sqlite_connection():
    engine = sa.create_engine("sqlite://")
    with engine.connect() as connection:
        _base_metadata().create_all(connection)
        _seed(connection)
        yield connection


def test_upgrade_downgrade_upgrade_on_sqlite(sqlite_connection):
    op = _operations(sqlite_connection)

    migration.upgrade(op, None, NoopTester())
    _assert_upgraded(sqlite_connection)
    assert _indexes(sqlite_connection, "imagestoragedigest") == ALIAS_INDEXES

    migration.downgrade(op, None, NoopTester())
    _assert_downgraded(sqlite_connection)

    migration.upgrade(op, None, NoopTester())
    _assert_upgraded(sqlite_connection)


def test_second_upgrade_is_noop(sqlite_connection):
    op = _operations(sqlite_connection)
    migration.upgrade(op, None, NoopTester())

    with _capture_ddl(sqlite_connection) as statements:
        migration.upgrade(op, None, NoopTester())

    assert statements == []
    _assert_upgraded(sqlite_connection)


def test_second_downgrade_is_noop(sqlite_connection):
    op = _operations(sqlite_connection)
    migration.upgrade(op, None, NoopTester())
    migration.downgrade(op, None, NoopTester())

    with _capture_ddl(sqlite_connection) as statements:
        migration.downgrade(op, None, NoopTester())

    assert statements == []
    _assert_downgraded(sqlite_connection)


class _TestingTester(NoopTester):
    def is_testing(self):
        return True


def _upgrade_with_alias_row(connection):
    op = _operations(connection)
    migration.upgrade(op, None, NoopTester())
    connection.execute(
        sa.text(
            "INSERT INTO imagestoragedigest (storage_id, algorithm, digest, created) "
            "VALUES (1, 'sha512', 'sha512:%s', CURRENT_TIMESTAMP)" % ("a" * 128)
        )
    )
    return op


def test_downgrade_refuses_while_alias_rows_exist(sqlite_connection, monkeypatch):
    monkeypatch.delenv(migration.FORCE_DOWNGRADE_ENV, raising=False)
    op = _upgrade_with_alias_row(sqlite_connection)

    with _capture_ddl(sqlite_connection) as statements:
        with pytest.raises(migration.AliasRowsExistError):
            migration.downgrade(op, None, NoopTester())

    assert statements == []
    _assert_upgraded(sqlite_connection)


def test_downgrade_override_drops_alias_rows(sqlite_connection, monkeypatch):
    monkeypatch.setenv(migration.FORCE_DOWNGRADE_ENV, "true")
    op = _upgrade_with_alias_row(sqlite_connection)

    migration.downgrade(op, None, NoopTester())
    _assert_downgraded(sqlite_connection)


def test_downgrade_skips_check_under_migration_test(sqlite_connection, monkeypatch):
    monkeypatch.delenv(migration.FORCE_DOWNGRADE_ENV, raising=False)
    op = _upgrade_with_alias_row(sqlite_connection)

    migration.downgrade(op, None, _TestingTester())
    _assert_downgraded(sqlite_connection)


def test_upgrade_finishes_partial_run(sqlite_connection):
    # A run that failed partway left the alias table and one column in place.
    op = _operations(sqlite_connection)
    migration._create_alias_table(op, sqlite_connection)
    op.add_column("manifestblob", sa.Column("digest_algorithms", sa.SmallInteger()))

    migration.upgrade(op, None, NoopTester())
    _assert_upgraded(sqlite_connection)


def test_existing_rows_read_null_in_new_columns(sqlite_connection):
    migration.upgrade(_operations(sqlite_connection), None, NoopTester())

    row = sqlite_connection.execute(
        sa.text("SELECT blob_id, digest_algorithms FROM uploadedblob WHERE id = 1")
    ).one()
    assert tuple(row) == (1, None)

    row = sqlite_connection.execute(
        sa.text("SELECT manifest_id, blob_id, digest_algorithms FROM manifestblob WHERE id = 1")
    ).one()
    assert tuple(row) == (7, 1, None)

    row = sqlite_connection.execute(
        sa.text("SELECT byte_count, sha_state, sha512_state " "FROM blobupload WHERE id = 1")
    ).one()
    assert tuple(row) == (42, "state", None)

    assert (
        sqlite_connection.execute(sa.text("SELECT COUNT(*) FROM imagestoragedigest")).scalar() == 0
    )


def _peewee_schema():
    """
    Creates the affected tables from the Peewee models in a scratch SQLite database
    and returns {table: (columns {name: null}, indexes {name: (columns, unique)})}.
    """
    models = [ImageStorage, ImageStorageDigest, UploadedBlob, ManifestBlob, BlobUpload]
    database = SqliteDatabase(":memory:")
    # Bind only these models. With refs and backrefs, peewee 3.13.1 rebinds the whole
    # model graph and restores it per model, which leaves every model on this database.
    with database.bind_ctx(models, bind_refs=False, bind_backrefs=False):
        database.create_tables(models)
        schema = {}
        for model in models:
            table_name = model._meta.table_name
            columns = {column.name: column.null for column in database.get_columns(table_name)}
            indexes = {
                index.name: (list(index.columns), bool(index.unique))
                for index in database.get_indexes(table_name)
            }
            schema[table_name] = (columns, indexes)
    database.close()
    return schema


def test_peewee_schema_restores_model_databases():
    before = {model: model._meta.database for model in all_models}
    _peewee_schema()
    assert {model: model._meta.database for model in all_models} == before


def test_models_match_migrated_schema(sqlite_connection):
    migration.upgrade(_operations(sqlite_connection), None, NoopTester())
    model_schema = _peewee_schema()

    # The new table: same columns, nullability and indexes.
    model_columns, model_indexes = model_schema["imagestoragedigest"]
    migrated_columns = {
        name: column["nullable"]
        for name, column in _columns(sqlite_connection, "imagestoragedigest").items()
    }
    assert migrated_columns == model_columns
    assert model_indexes == ALIAS_INDEXES
    assert _indexes(sqlite_connection, "imagestoragedigest") == ALIAS_INDEXES

    foreign_keys = sa.inspect(sqlite_connection).get_foreign_keys("imagestoragedigest")
    assert [(fk["constrained_columns"], fk["referred_table"]) for fk in foreign_keys] == [
        (["storage_id"], "imagestorage")
    ]

    # The new columns on existing tables: present and nullable in both, no new index.
    for table_name, column_names in NEW_COLUMNS.items():
        model_columns, model_indexes = model_schema[table_name]
        migrated = _columns(sqlite_connection, table_name)
        for column_name in column_names:
            assert model_columns[column_name] is True
            assert migrated[column_name]["nullable"] is True
        for columns, _ in model_indexes.values():
            assert not column_names & set(columns)


def test_new_fields_have_no_peewee_default():
    fields = [
        UploadedBlob.digest_algorithms,
        ManifestBlob.digest_algorithms,
        BlobUpload.sha512_state,
    ]
    for field in fields:
        assert field.null is True, field.name
        assert field.default is None, field.name

    assert ImageStorageDigest.storage.index is False
    assert ImageStorageDigest.storage.unique is False


def _postgres_uri():
    uri = os.environ.get("TEST_DATABASE_URI", "")
    return uri if uri.startswith("postgresql") else None


@pytest.fixture()
def postgres_schema():
    """
    A throwaway PostgreSQL schema holding the pre-migration tables, so the test does
    not touch the Quay schema in the same database.
    """
    uri = _postgres_uri()
    if uri is None:
        pytest.skip("requires TEST_DATABASE_URI pointing at PostgreSQL")

    schema = "sha512_migration_%s" % uuid.uuid4().hex[:12]
    admin = sa.create_engine(uri, poolclass=sa.pool.NullPool)
    with admin.connect() as connection:
        connection.execute(sa.text("CREATE SCHEMA %s" % schema))

    # Created after the schema exists, so the dialect sees it as the default schema.
    engine = sa.create_engine(
        uri, connect_args={"options": "-c search_path=%s" % schema}, poolclass=sa.pool.NullPool
    )
    try:
        with engine.begin() as connection:
            _base_metadata().create_all(connection)
            _seed(connection)
        yield engine, schema
    finally:
        engine.dispose()
        with admin.connect() as connection:
            connection.execute(sa.text("DROP SCHEMA %s CASCADE" % schema))
        admin.dispose()


def _hold_lock(engine, table_name):
    holder = engine.connect()
    transaction = holder.begin()
    holder.execute(sa.text("LOCK TABLE %s IN ACCESS EXCLUSIVE MODE" % table_name))
    return holder, transaction


def test_postgres_lock_timeout_retries_then_succeeds(postgres_schema, monkeypatch):
    engine, _ = postgres_schema
    monkeypatch.setattr(migration, "LOCK_TIMEOUT_SECONDS", 1)
    monkeypatch.setattr(migration, "LOCK_RETRIES", 3)
    monkeypatch.setattr(migration, "LOCK_RETRY_PAUSE_SECONDS", 0)

    holder, transaction = _hold_lock(engine, "manifestblob")
    pauses = []

    def release_on_pause(seconds):
        # The first lock timeout releases the lock, so the retry succeeds.
        pauses.append(seconds)
        if transaction.is_active:
            transaction.commit()

    monkeypatch.setattr(migration.time, "sleep", release_on_pause)

    try:
        with engine.connect() as connection:
            migration.upgrade(_operations(connection), None, NoopTester())

            assert pauses == [0]
            _assert_upgraded(connection)
            # The session lock timeout is restored after each step.
            assert connection.execute(sa.text("SHOW lock_timeout")).scalar() == "0"

            row = connection.execute(
                sa.text("SELECT digest_algorithms FROM manifestblob WHERE id = 1")
            ).one()
            assert tuple(row) == (None,)

            migration.downgrade(_operations(connection), None, NoopTester())
            _assert_downgraded(connection)
    finally:
        if transaction.is_active:
            transaction.rollback()
        holder.close()


def test_postgres_lock_timeout_fails_after_retries(postgres_schema, monkeypatch):
    engine, _ = postgres_schema
    monkeypatch.setattr(migration, "LOCK_TIMEOUT_SECONDS", 1)
    monkeypatch.setattr(migration, "LOCK_RETRIES", 2)
    monkeypatch.setattr(migration, "LOCK_RETRY_PAUSE_SECONDS", 0)

    pauses = []
    monkeypatch.setattr(migration.time, "sleep", pauses.append)

    holder, transaction = _hold_lock(engine, "blobupload")
    try:
        with engine.connect() as connection:
            with pytest.raises(sa.exc.OperationalError) as excinfo:
                migration.upgrade(_operations(connection), None, NoopTester())

            assert excinfo.value.orig.pgcode == "55P03"
            assert pauses == [0, 0]
            assert connection.execute(sa.text("SHOW lock_timeout")).scalar() == "0"
    finally:
        transaction.rollback()
        holder.close()

    # The steps before the locked table are committed; the locked one is not.
    with engine.connect() as connection:
        assert "digest_algorithms" in _columns(connection, "manifestblob")
        assert "sha512_state" not in _columns(connection, "blobupload")

    # Once the lock is gone, the next run finishes the remaining step.
    with engine.connect() as connection:
        migration.upgrade(_operations(connection), None, NoopTester())
        _assert_upgraded(connection)


def test_sqlalchemy_bridge_matches_new_schema(sqlite_connection):
    metadata = gen_sqlalchemy_metadata(all_models, LEGACY_INDEX_MAP)

    alias = metadata.tables["imagestoragedigest"]
    alias_indexes = {
        index.name: ([column.name for column in index.columns], index.unique)
        for index in alias.indexes
    }
    assert alias_indexes == ALIAS_INDEXES

    for table_name in ("uploadedblob", "manifestblob"):
        column_type = metadata.tables[table_name].columns["digest_algorithms"].type
        assert isinstance(column_type, sa.SmallInteger), table_name

    # EnumField subclasses SmallIntegerField but stays Integer.
    state_type = metadata.tables["repository"].columns["state"].type
    assert type(state_type) is sa.Integer

    migration.upgrade(_operations(sqlite_connection), None, NoopTester())
    for table_name in ("uploadedblob", "manifestblob"):
        migrated = _columns(sqlite_connection, table_name)["digest_algorithms"]["type"]
        assert isinstance(migrated, sa.SmallInteger), table_name
