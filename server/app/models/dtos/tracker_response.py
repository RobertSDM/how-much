from uuid import UUID

from pydantic import BaseModel


class TrackerResponse(BaseModel):
    message: str
    tracker_id: UUID
