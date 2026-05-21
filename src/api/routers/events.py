from fastapi import APIRouter, HTTPException
from loguru import logger

from src.models.events import UserEvent

router = APIRouter()


@router.post("/events", status_code=202)
async def ingest_event(event: UserEvent):
    logger.info(f"Ingested event: {event.event_type} for user {event.user_id}")
    return {"status": "accepted", "event_id": f"evt_{id(event)}"}


@router.get("/users/{user_id}/profile")
async def get_user_profile(user_id: str):
    raise HTTPException(status_code=501, detail="Not implemented yet")
