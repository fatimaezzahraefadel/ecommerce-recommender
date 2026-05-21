from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class Product(BaseModel):
    product_id: str = Field(..., description="Unique product identifier")
    name: str = Field(..., description="Product name")
    description: Optional[str] = Field(None, description="Product description")
    enhanced_description: Optional[str] = Field(None, description="LLM-enhanced product description")
    category: str = Field(..., description="Product category")
    subcategory: Optional[str] = Field(None, description="Product subcategory")
    tags: List[str] = Field(default_factory=list, description="Product tags")
    price: float = Field(..., ge=0, description="Product price")
    brand: Optional[str] = Field(None, description="Product brand")
    embedding: Optional[List[float]] = Field(None, description="Semantic embedding vector")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "prod_456",
                "name": "Wireless Headphones",
                "description": "Basic description",
                "category": "Electronics",
                "subcategory": "Audio",
                "tags": ["wireless", "audio", "headphones"],
                "price": 99.99,
                "brand": "TechBrand",
            }
        }


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    category: str
    subcategory: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    price: float
    brand: Optional[str] = None
