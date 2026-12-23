"""add tag history pagination index

Revision ID: 375fce031ab6
Revises: 78f840600e4c
Create Date: 2026-12-23 11:42:52.285422

"""

# revision identifiers, used by Alembic.
revision = "375fce031ab6"
down_revision = "78f840600e4c"

import sqlalchemy as sa
from sqlalchemy.engine.reflection import Inspector

# Matches the ORDER BY of the tag-history paging query (Q1 in
# data/model/oci/tag.py:list_repository_tag_history): an equality prefix on
# repository_id, then the mixed ordering lifetime_start_ms DESC, name ASC, so the
# planner can satisfy the sort with a forward index scan and no sort node. The
# trailing id ASC makes index entries unique, so the index can also back keyset
# (cursor) pagination later.
INDEX_NAME = "tag_repository_id_lifetime_start_ms_name_id"


def _drop_invalid_index(bind, index_name):
    """Drop an index if it exists and is marked invalid (e.g. from a failed CONCURRENTLY)."""
    is_valid = bind.execute(
        sa.text(
            "SELECT i.indisvalid FROM pg_class c "
            "JOIN pg_index i ON i.indexrelid = c.oid "
            "WHERE c.relname = :name"
        ),
        {"name": index_name},
    ).scalar()
    if is_valid is not None and not is_valid:
        bind.execute(sa.text(f"DROP INDEX IF EXISTS {index_name}"))
        return True
    return False


def upgrade(op, tables, tester):
    bind = op.get_bind()
    inspector = Inspector.from_engine(bind)
    tag_indexes = {i["name"] for i in inspector.get_indexes("tag")}

    # Clean up any invalid index left behind by a previously failed CONCURRENTLY attempt,
    # so the create below rebuilds it instead of silently skipping it.
    if bind.dialect.name == "postgresql":
        if INDEX_NAME in tag_indexes and _drop_invalid_index(bind, INDEX_NAME):
            tag_indexes.discard(INDEX_NAME)

    if INDEX_NAME not in tag_indexes:
        with op.get_context().autocommit_block():
            op.create_index(
                INDEX_NAME,
                "tag",
                # Mixed ASC/DESC index columns are expressed with sa.text() per the Alembic
                # operation reference (op.create_index accepts "string column names and/or
                # text() constructs"):
                # https://alembic.sqlalchemy.org/en/latest/ops.html#create-index
                [
                    "repository_id",
                    sa.text("lifetime_start_ms DESC"),
                    "name",
                    "id",
                ],
                unique=False,
                postgresql_concurrently=True,
            )


def downgrade(op, tables, tester):
    bind = op.get_bind()
    inspector = Inspector.from_engine(bind)
    tag_indexes = {i["name"] for i in inspector.get_indexes("tag")}
    if INDEX_NAME in tag_indexes:
        with op.get_context().autocommit_block():
            op.drop_index(
                INDEX_NAME,
                table_name="tag",
                postgresql_concurrently=True,
            )
