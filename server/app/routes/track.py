from uuid import uuid4

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.engine import get_session
from app.models.dtos.monitor_product import MonitorProduct
from app.models.dtos.tracker_response import TrackerResponse
from app.models.entities.tracker import Tracker

track_route = APIRouter(prefix="/track", tags=["tracking"])


@track_route.post("", response_model=TrackerResponse)
async def create_tracker(
    monitor_request: MonitorProduct,
    session: Session = Depends(get_session),
) -> TrackerResponse:
    """Create a new product tracker for price monitoring."""
    tracker = Tracker(
        id=uuid4(),
        query=monitor_request.product,
        currency=monitor_request.currency,
        target=monitor_request.target,
        threshold=monitor_request.threshold,
        marketplace=monitor_request.marketplace,
    )
    
    session.add(tracker)
    session.commit()
    session.refresh(tracker)
    
    return TrackerResponse(
        message="Product monitoring started",
        tracker_id=tracker.id,
    )
