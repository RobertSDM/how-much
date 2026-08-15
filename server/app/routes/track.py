from decimal import Decimal

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.engine import get_session
from app.models.dtos.monitor_product import MonitorProduct
from app.models.dtos.tracker_response import TrackerResponse
from app.service.price_monitoring import PriceMonitoring

track_route = APIRouter(prefix="/track", tags=["tracking"])


@track_route.post("", response_model=TrackerResponse)
async def create_tracker(
    monitor_request: MonitorProduct,
    session: Session = Depends(get_session),
) -> TrackerResponse:
    """Create a new product tracker for price monitoring."""
    price_monitoring = PriceMonitoring(session)
    
    tracker = price_monitoring.monitor(
        product=monitor_request.product,
        target=Decimal(str(monitor_request.target)),
        threshold=Decimal(str(monitor_request.threshold)),
        currency=monitor_request.currency,
        marketplace=monitor_request.marketplace,
    )
    
    return TrackerResponse(
        message="Product monitoring started",
        tracker_id=tracker.id,
    )
