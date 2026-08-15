from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel


class PriceHistory(BaseModel):
    id: UUID
    price: Decimal
    discount: Decimal
    timestamp: datetime
    product_id: UUID
    product_name: str
    product_rating: int
