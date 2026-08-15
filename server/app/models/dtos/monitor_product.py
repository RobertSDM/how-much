from pydantic import BaseModel, Field

from app.models.marketplace import Marketplace


class MonitorProduct(BaseModel):
    marketplace: Marketplace
    product: str
    target: float = Field(..., gt=0)
    threshold: float = Field(..., gt=0)
    currency: str = Field(..., min_length=1, max_length=3)

