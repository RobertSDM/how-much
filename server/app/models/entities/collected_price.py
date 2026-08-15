import datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import DECIMAL, CheckConstraint, DateTime, ForeignKey, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.database.engine import Base


class CollectedPrice(Base):
    __tablename__ = "collected_prices"

    __table_args__ = (CheckConstraint("price > 0", name="ck_price_positive"),)

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    tracker_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("trackers.id"),
        nullable=False,
    )
    product_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("products.id"),
        deferred=True,
    )
    price: Mapped[Decimal] = mapped_column(DECIMAL, nullable=False)
    discount: Mapped[Decimal] = mapped_column(DECIMAL, nullable=False)
    timestamp: Mapped[datetime.datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.datetime.utcnow,
    )
