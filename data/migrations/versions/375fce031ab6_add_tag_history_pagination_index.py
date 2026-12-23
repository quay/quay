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


def _index_is_valid(bind, index_name):
    """Returns True if the index exists and is valid, False if it is invalid (e.g. left
    behind by a failed CREATE INDEX CONCURRENTLY), or None if it does not exist.

    The lookup is scoped to the visible ``tag`` table via a regclass cast (which resolves
    through the search path, like the Inspector and unqualified DDL do) so same-named
    indexes in other schemas cannot affect the result.
    """
    return bind.execute(
        sa.text(
            "SELECT i.indisvalid FROM pg_class c "
            "JOIN pg_index i ON i.indexrelid = c.oid "
            "WHERE c.relname = :name AND i.indrelid = 'tag'::regclass"
        ),
        {"name": index_name},
    ).scalar()


def upgrade(op, tables, tester):
    bind = op.get_bind()
    inspector = Inspector.from_engine(bind)
    tag_indexes = {i["name"] for i in inspector.get_indexes("tag")}

    # Detect an invalid index left behind by a previously failed CONCURRENTLY attempt, so it
    # is rebuilt below instead of being skipped by the existence guard.
    rebuild_invalid = (
        bind.dialect.name == "postgresql"
        and INDEX_NAME in tag_indexes
        and _index_is_valid(bind, INDEX_NAME) is False
    )

    if rebuild_invalid or INDEX_NAME not in tag_indexes:
        with op.get_context().autocommit_block():
            if rebuild_invalid:
                # Drop CONCURRENTLY as well: a plain DROP INDEX would take an ACCESS
                # EXCLUSIVE lock on the (very large) tag table.
                bind.execute(sa.text(f"DROP INDEX CONCURRENTLY IF EXISTS {INDEX_NAME}"))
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
