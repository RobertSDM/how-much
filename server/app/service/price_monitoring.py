from abc import ABC
from datetime import datetime
from decimal import Decimal
from typing import List
from uuid import UUID, uuid4

from sqlalchemy.orm import Session

from app.models.marketplace import Marketplace
from app.models.entities.tracker import Tracker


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
    ) -> List[any]:
        """Retrieve price history for a tracker."""
        pass

    def remove(self, tracker_id: UUID) -> None:
        """Remove a tracker and associated price history."""
        pass
