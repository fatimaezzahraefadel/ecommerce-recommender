from fastapi import APIRouter, HTTPException
from loguru import logger

from src.models.products import Product, ProductCreate

router = APIRouter()


@router.post("/products", response_model=Product)
async def create_product(product: ProductCreate):
    logger.info(f"Creating product: {product.name}")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    logger.info(f"Getting product {product_id}")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get("/products")
async def list_products(skip: int = 0, limit: int = 100):
    logger.info("Listing products")
    raise HTTPException(status_code=501, detail="Not implemented yet")
