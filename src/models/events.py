from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class EventType(str, Enum):
    CLICK = "click"
    VIEW = "view"
    PURCHASE = "purchase"
    CART_ADD = "cart_add"
    CART_REMOVE = "cart_remove"


class UserEvent(BaseModel):
    user_id: str = Field(..., description="Unique identifier of the user")
    product_id: str = Field(..., description="Unique identifier of the product")
    event_type: EventType = Field(..., description="Type of user event")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Timestamp of the event")
    session_id: Optional[str] = Field(None, description="Session identifier")
    time_spent: Optional[int] = Field(None, description="Time spent on page in milliseconds")
    metadata: Optional[dict] = Field(None, description="Additional metadata")

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user_123",
                "product_id": "prod_456",
                "event_type": "click",
                "session_id": "session_abc",
                "time_spent": 5000,
            }
        }
