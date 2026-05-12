"""initial schema

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-05-12 00:00:00.000000
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001_initial_schema"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    note_visibility = postgresql.ENUM("public", "private", name="note_visibility")
    note_visibility.create(op.get_bind(), checkfirst=True)
    existing_note_visibility = postgresql.ENUM(
        "public",
        "private",
        name="note_visibility",
        create_type=False,
    )

    op.create_table(
        "notes",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("author", sa.String(length=120), nullable=False),
        sa.Column("visibility", existing_note_visibility, nullable=False, server_default="private"),
        sa.Column("version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("version > 0", name="ck_notes_version_positive"),
    )

    op.create_table(
        "blocks",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("note_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("parent_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("content", sa.Text(), nullable=False, server_default=""),
        sa.Column("order_index", sa.Integer(), nullable=False),
        sa.Column("depth", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("order_index >= 0", name="ck_blocks_order_index_nonnegative"),
        sa.CheckConstraint("depth >= 0", name="ck_blocks_depth_nonnegative"),
        sa.ForeignKeyConstraint(["note_id"], ["notes.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["parent_id"], ["blocks.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_blocks_note_id", "blocks", ["note_id"])
    op.create_index("ix_blocks_parent_id", "blocks", ["parent_id"])
    op.create_index(
        "uq_blocks_note_parent_order",
        "blocks",
        ["note_id", "parent_id", "order_index"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index("uq_blocks_note_parent_order", table_name="blocks")
    op.drop_index("ix_blocks_parent_id", table_name="blocks")
    op.drop_index("ix_blocks_note_id", table_name="blocks")
    op.drop_table("blocks")
    op.drop_table("notes")

    note_visibility = postgresql.ENUM("public", "private", name="note_visibility")
    note_visibility.drop(op.get_bind(), checkfirst=True)
