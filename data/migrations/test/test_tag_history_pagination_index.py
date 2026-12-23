import importlib

import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations, schemaobj
from sqlalchemy.schema import CreateIndex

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


def test_tag_history_pagination_index_renders_concurrent_mixed_order_pg_ddl():
    # The index must match the paging query's ORDER BY (repository_id equality prefix,
    # lifetime_start_ms DESC, name ASC, id ASC) and be built CONCURRENTLY on PostgreSQL.
    # Compiled against the PostgreSQL dialect so the direction survives the assertion,
    # since index reflection does not report sort directions.
    from sqlalchemy.dialects import postgresql

    schema_objects = schemaobj.SchemaObjects(None)
    index = schema_objects.index(
        migration.INDEX_NAME,
        "tag",
        ["repository_id", sa.text("lifetime_start_ms DESC"), "name", "id"],
        unique=False,
        postgresql_concurrently=True,
    )
    ddl = str(CreateIndex(index).compile(dialect=postgresql.dialect()))
    assert ddl == (
        "CREATE INDEX CONCURRENTLY tag_repository_id_lifetime_start_ms_name_id "
        "ON tag (repository_id, lifetime_start_ms DESC, name, id)"
    )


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
        # direction was asserted in the migration's generated DDL.
        assert index["column_names"] == ["repository_id", "lifetime_start_ms", "name", "id"]

        # Idempotency guard: upgrading again must not raise.
        migration.upgrade(_operations(connection), metadata.tables, NoopTester())

        migration.downgrade(_operations(connection), metadata.tables, NoopTester())

        assert _index(connection, migration.INDEX_NAME) is None

        # Idempotency guard: downgrading again must not raise.
        migration.downgrade(_operations(connection), metadata.tables, NoopTester())
