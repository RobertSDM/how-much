from typing import List
from uuid import UUID

from sqlalchemy import ARRAY, CheckConstraint, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.database.engine import Base
from app.models.marketplace import Marketplace


class Product(Base):
    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint("length(name) <= 100", name="ck_name_length"),
        CheckConstraint("length(description) <= 1000", name="ck_description_length"),
        CheckConstraint("rating >= 0 AND rating <= 10", name="ck_rating_range"),
        CheckConstraint("discount >= 0 AND discount <= 100", name="ck_discount_range"),
    )

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    rating: Mapped[int]
    discount: Mapped[int]
    name: Mapped[str]
    imgs: Mapped[List[str]] = mapped_column(ARRAY(String), nullable=False)
    description: Mapped[str]
    marketplace: Mapped[Marketplace]
    categories: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=False)
    tags: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=False)
