import importlib
import io
from unittest.mock import MagicMock, patch

import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations

from data.migrations.tester import NoopTester

# The migration module name starts with a digit (alembic-generated), so it cannot be
# imported with a regular import statement.
migration = importlib.import_module(
    "data.migrations.versions.375fce031ab6_add_tag_history_pagination_index"
)


def _operations(connection):
    # Mirrors data/migrations/env.py: transactional_ddl is disabled and operations run on a
    # connection that is not inside an external transaction, which is what allows the
    # migration's autocommit_block (CREATE INDEX CONCURRENTLY) to work.
    context = MigrationContext.configure(
        connection, opts={"render_as_batch": True, "transactional_ddl": False}
    )
    return Operations(context)


def _index(connection, index_name):
    return next(
        (
            index
            for index in sa.inspect(connection).get_indexes("tag")
            if index["name"] == index_name
        ),
        None,
    )


class _OfflineOperations:
    """Delegates to an Operations instance but serves get_bind() from a mock bind.

    Operations.get_bind cannot be patched directly: its module-level proxy machinery rejects
    mock objects. The migration only needs get_bind() for the dialect check and the invalid
    index recovery queries, both of which the mock bind serves.
    """

    def __init__(self, operations, bind):
        self._operations = operations
        self._bind = bind

    def get_bind(self):
        return self._bind

    def __getattr__(self, name):
        return getattr(self._operations, name)


def _offline_pg_operations(output_buffer):
    """Operations bound to an offline (as_sql) PostgreSQL context, which compiles DDL into
    output_buffer instead of executing it. Index reflection cannot report sort directions and
    SQLite ignores postgresql_concurrently, so the migration's DDL is asserted here."""
    context = MigrationContext.configure(
        dialect_name="postgresql", opts={"as_sql": True, "output_buffer": output_buffer}
    )

    bind = MagicMock()
    bind.dialect.name = "postgresql"
    return _OfflineOperations(Operations(context), bind), bind


def test_tag_history_pagination_index_migration_upgrade_and_downgrade():
    engine = sa.create_engine("sqlite://")
    metadata = sa.MetaData()
    sa.Table(
        "tag",
        metadata,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("repository_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("lifetime_start_ms", sa.BigInteger(), nullable=False),
        sa.Column("lifetime_end_ms", sa.BigInteger(), nullable=True),
    )

    with engine.begin() as connection:
        metadata.create_all(connection)

    with engine.connect() as connection:
        migration.upgrade(_operations(connection), metadata.tables, NoopTester())

        index = _index(connection, migration.INDEX_NAME)
        assert index is not None
        assert not index["unique"]
        # The indexed columns in order. Note that index reflection only reports column names,
        # not sort directions, so the DESC on lifetime_start_ms is not visible here; the
        # direction is asserted against the PostgreSQL DDL below.
        assert index["column_names"] == ["repository_id", "lifetime_start_ms", "name", "id"]

        # Idempotency guard: upgrading again must not raise.
        migration.upgrade(_operations(connection), metadata.tables, NoopTester())

        migration.downgrade(_operations(connection), metadata.tables, NoopTester())

        assert _index(connection, migration.INDEX_NAME) is None

        # Idempotency guard: downgrading again must not raise.
        migration.downgrade(_operations(connection), metadata.tables, NoopTester())


def test_tag_history_pagination_index_renders_concurrent_mixed_order_pg_ddl():
    """The migration's own upgrade()/downgrade() must emit CREATE/DROP INDEX CONCURRENTLY with
    the mixed ASC/DESC column order matching the paging query's ORDER BY."""
    out = io.StringIO()
    operations, bind = _offline_pg_operations(out)

    with patch.object(migration, "Inspector") as inspector_cls:
        inspector_cls.from_engine.return_value.get_indexes.return_value = []
        migration.upgrade(operations, {}, None)

        # Make the guard see the freshly created index so downgrade emits its DDL.
        inspector_cls.from_engine.return_value.get_indexes.return_value = [
            {"name": migration.INDEX_NAME}
        ]
        migration.downgrade(operations, {}, None)

    ddl = out.getvalue()
    assert (
        "CREATE INDEX CONCURRENTLY tag_repository_id_lifetime_start_ms_name_id "
        "ON tag (repository_id, lifetime_start_ms DESC, name, id)" in ddl
    )
    assert "DROP INDEX CONCURRENTLY tag_repository_id_lifetime_start_ms_name_id" in ddl


def test_tag_history_pagination_index_rebuilds_invalid_index():
    """An invalid index left behind by a failed CREATE INDEX CONCURRENTLY must be dropped
    CONCURRENTLY (a plain DROP INDEX would lock the very table the index protects) and
    recreated, not skipped by the existence guard."""
    out = io.StringIO()
    operations, bind = _offline_pg_operations(out)

    # pg_index reports the index exists but is invalid.
    bind.execute.return_value.scalar.return_value = False

    with patch.object(migration, "Inspector") as inspector_cls:
        inspector_cls.from_engine.return_value.get_indexes.return_value = [
            {"name": migration.INDEX_NAME}
        ]
        migration.upgrade(operations, {}, None)

    executed = [str(call.args[0].text) for call in bind.execute.call_args_list]
    assert any("indisvalid" in sql for sql in executed)
    assert any(
        sql.startswith(f"DROP INDEX CONCURRENTLY IF EXISTS {migration.INDEX_NAME}")
        for sql in executed
    )
    assert (
        "CREATE INDEX CONCURRENTLY tag_repository_id_lifetime_start_ms_name_id "
        "ON tag (repository_id, lifetime_start_ms DESC, name, id)" in out.getvalue()
    )
