from abc import ABC
from datetime import datetime
from decimal import Decimal
from typing import List
from uuid import UUID, uuid4

from sqlalchemy import and_
from sqlalchemy.orm import Session

from app.models.marketplace import Marketplace
from app.models.entities.tracker import Tracker
from app.models.entities.collected_price import CollectedPrice
from app.models.entities.product import Product
from app.models.dtos.price_history import PriceHistory


class PriceMonitoring(ABC):
    """Service for managing price monitoring of products."""

    def __init__(self, session: Session):
        self.session = session

    def monitor(
        self,
        product: str,
        target: Decimal,
        threshold: Decimal,
        currency: str,
        marketplace: Marketplace,
    ) -> Tracker:
        """
        Create a new product tracker for price monitoring.

        Args:
            product: The product name/query to monitor
            target: Target price for the product
            threshold: Acceptable price threshold
            currency: Currency for price comparison
            marketplace: Target marketplace for monitoring

        Returns:
            The created Tracker entity
        """
        tracker = Tracker(
            id=uuid4(),
            query=product,
            currency=currency,
            target=target,
            threshold=threshold,
            marketplace=marketplace,
        )

        self.session.add(tracker)
        self.session.commit()
        self.session.refresh(tracker)

        return tracker

    def history(
        self, tracker_id: UUID, start: datetime = None, end: datetime = None
    ) -> List[PriceHistory]:
        """
        Retrieve price history for a tracker with optional date filtering.

        Args:
            tracker_id: The ID of the tracker to get history for
            start: Optional start date for filtering
            end: Optional end date for filtering

        Returns:
            List of PriceHistory objects ordered by timestamp (newest first)
        """
        query = (
            self.session.query(
                CollectedPrice.id,
                CollectedPrice.price,
                CollectedPrice.discount,
                CollectedPrice.timestamp,
                CollectedPrice.product_id,
                Product.name.label("product_name"),
                Product.rating.label("product_rating"),
            )
            .join(Product, CollectedPrice.product_id == Product.id)
            .filter(CollectedPrice.tracker_id == tracker_id)
        )

        if start is not None:
            query = query.filter(CollectedPrice.timestamp >= start)

        if end is not None:
            query = query.filter(CollectedPrice.timestamp <= end)

        results = query.order_by(CollectedPrice.timestamp.desc()).all()

        return [
            PriceHistory(
                id=row.id,
                price=row.price,
                discount=row.discount,
                timestamp=row.timestamp,
                product_id=row.product_id,
                product_name=row.product_name,
                product_rating=row.product_rating,
            )
            for row in results
        ]

    def remove(self, tracker_id: UUID) -> None:
        """Remove a tracker and associated price history."""
        pass
