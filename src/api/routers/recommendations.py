from fastapi import APIRouter, HTTPException
from loguru import logger

from src.models.recommendations import RecommendationRequest, RecommendationResponse

router = APIRouter()


@router.get("/recommendations/{user_id}", response_model=RecommendationResponse)
async def get_recommendations(
    user_id: str,
    limit: int = 10,
    category: str | None = None,
):
    logger.info(f"Getting recommendations for user {user_id}")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/recommendations/similar/{product_id}")
async def get_similar_products(product_id: str, limit: int = 10):
    logger.info(f"Getting similar products for {product_id}")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/recommendations/trending")
async def get_trending(limit: int = 10):
    logger.info("Getting trending products")
    raise HTTPException(status_code=501, detail="Not implemented yet")
