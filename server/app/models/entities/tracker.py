from decimal import Decimal
from typing import Optional
from uuid import UUID

from sqlalchemy import DECIMAL, ForeignKey, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.database.engine import Base
from app.models.marketplace import Marketplace


class Tracker(Base):
    __tablename__ = "trackers"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    query: Mapped[str]
    tracker_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True), ForeignKey("trackers.id"), nullable=False
    )
    currency: Mapped[str]
    target: Mapped[Decimal] = mapped_column(DECIMAL, nullable=False)
    threshold: Mapped[Decimal] = mapped_column(DECIMAL, nullable=False)
    marketplace: Mapped[Optional[Marketplace]]
