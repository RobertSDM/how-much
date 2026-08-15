"""Add tracker_id to CollectedPrice entity.

Revision ID: 20260815_01
Revises: 20260814_01
Create Date: 2026-08-15 00:00:00
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "20260815_01"
down_revision: Union[str, Sequence[str], None] = "20260814_01"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add tracker_id column to collected_prices table."""
    op.add_column(
        "collected_prices",
        sa.Column("tracker_id", sa.Uuid(), nullable=False),
    )
    op.create_foreign_key(
        "fk_collected_prices_tracker_id",
        "collected_prices",
        "trackers",
        ["tracker_id"],
        ["id"],
    )


def downgrade() -> None:
    """Remove tracker_id column from collected_prices table."""
    op.drop_constraint(
        "fk_collected_prices_tracker_id",
        "collected_prices",
        type_="foreignkey",
    )
    op.drop_column("collected_prices", "tracker_id")
