"""Create initial application tables.

Revision ID: 20260814_01
Revises:
Create Date: 2026-08-14 00:00:00
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision: str = "20260814_01"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

marketplace = postgresql.ENUM(
    "mercado_libre", "amazon", name="marketplace", create_type=False,
)


def upgrade() -> None:
    """Create the marketplace type and initial application tables."""

    marketplace.create(op.get_bind(), checkfirst=True)
    op.create_table(
        "products",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("img", sa.String(), nullable=False),
        sa.Column("source_img", sa.String(), nullable=False),
        sa.Column("description", sa.String(), nullable=False),
        sa.Column("marketplace", marketplace, nullable=False),
        sa.Column("categories", postgresql.ARRAY(sa.String()), nullable=False),
        sa.Column("tags", postgresql.ARRAY(sa.String()), nullable=False),
        sa.CheckConstraint("length(name) <= 100", name="ck_name_length"),
        sa.CheckConstraint("length(description) <= 1000", name="ck_description_length"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "trackers",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("query", sa.String(), nullable=False),
        sa.Column("currency", sa.String(), nullable=False),
        sa.Column("target", sa.DECIMAL(), nullable=False),
        sa.Column("threshold", sa.DECIMAL(), nullable=False),
        sa.Column("marketplace", marketplace, nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "collected_prices",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("product_id", sa.Uuid(), nullable=False),
        sa.Column("price", sa.DECIMAL(), nullable=False),
        sa.Column("discount", sa.DECIMAL(), nullable=False),
        sa.Column("timestamp", sa.DateTime(), nullable=False),
        sa.CheckConstraint("price > 0", name="ck_price_positive"),
        sa.ForeignKeyConstraint(["product_id"], ["products.id"]),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    """Remove all tables and the marketplace enum created by this revision."""

    op.drop_table("collected_prices")
    op.drop_table("trackers")
    op.drop_table("products")
    marketplace.drop(op.get_bind(), checkfirst=True)
