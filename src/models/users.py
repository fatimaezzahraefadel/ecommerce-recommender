from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    user_id: str = Field(..., description="Unique user identifier")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    category_scores: Dict[str, float] = Field(default_factory=dict, description="Interest scores per category")
    product_interactions: Dict[str, int] = Field(default_factory=dict, description="Interaction count per product")
    purchased_products: List[str] = Field(default_factory=list, description="List of purchased product IDs")
    viewed_products: List[str] = Field(default_factory=list, description="List of viewed product IDs")
    preference_vector: Optional[List[float]] = Field(None, description="Semantic preference vector")
    segments: List[str] = Field(default_factory=list, description="User segments")
    profile_summary: Optional[str] = Field(None, description="LLM-generated profile summary")
    total_views: int = Field(default=0, description="Total product views")
    total_purchases: int = Field(default=0, description="Total purchases")
    total_cart_adds: int = Field(default=0, description="Total cart additions")
    last_activity: Optional[datetime] = Field(None, description="Timestamp of last user activity")

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user_123",
                "category_scores": {"Electronics": 0.85, "Books": 0.4},
                "total_views": 150,
                "total_purchases": 12,
            }
        }
