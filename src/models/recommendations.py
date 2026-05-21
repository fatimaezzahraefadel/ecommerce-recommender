from datetime import datetime
from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field


class RecommendationType(str, Enum):
    COLLABORATIVE = "collaborative"
    CONTENT_BASED = "content_based"
    HYBRID = "hybrid"
    TRENDING = "trending"


class Recommendation(BaseModel):
    recommendation_id: Optional[str] = Field(None, description="Unique recommendation identifier")
    user_id: str = Field(..., description="User identifier")
    product_id: str = Field(..., description="Recommended product identifier")
    score: float = Field(..., ge=0, le=1, description="Recommendation score")
    type: RecommendationType = Field(..., description="Type of recommendation")
    explanation: Optional[str] = Field(None, description="LLM-generated explanation")
    rank: Optional[int] = Field(None, description="Position in recommendation list")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    clicked: bool = Field(default=False, description="Whether the recommendation was clicked")
    purchased: bool = Field(default=False, description="Whether the product was purchased")

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user_123",
                "product_id": "prod_456",
                "score": 0.89,
                "type": "hybrid",
                "explanation": "Nous vous suggérons ce produit car vous avez consulté des articles similaires.",
                "rank": 1,
            }
        }


class RecommendationRequest(BaseModel):
    user_id: str
    limit: int = Field(default=10, ge=1, le=50, description="Number of recommendations to return")
    category: Optional[str] = Field(None, description="Filter by category")
    exclude_purchased: bool = Field(default=True, description="Exclude already purchased products")
    exclude_viewed: bool = Field(default=False, description="Exclude already viewed products")


class RecommendationResponse(BaseModel):
    user_id: str
    recommendations: List[Recommendation]
    total_count: int
    generated_at: datetime = Field(default_factory=datetime.utcnow)



