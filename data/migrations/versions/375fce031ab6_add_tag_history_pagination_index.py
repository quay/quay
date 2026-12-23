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


def upgrade(op, tables, tester):
    bind = op.get_bind()
    inspector = Inspector.from_engine(bind)
    tag_indexes = inspector.get_indexes("tag")
    if not INDEX_NAME in [i["name"] for i in tag_indexes]:
        with op.get_context().autocommit_block():
            op.create_index(
                INDEX_NAME,
                "tag",
                # Mixed ASC/DESC index columns are expressed with sa.text() per the Alembic
                # operation reference (op.create_index accepts "string column names and/or
                # text() constructs"): https://alembic.sqlalchemy.org/en/latest/ops.html#create-index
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
    tag_indexes = inspector.get_indexes("tag")
    if INDEX_NAME in [i["name"] for i in tag_indexes]:
        with op.get_context().autocommit_block():
            op.drop_index(
                INDEX_NAME,
                table_name="tag",
                postgresql_concurrently=True,
            )
