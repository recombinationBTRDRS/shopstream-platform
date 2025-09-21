# microservices/product-service/app/schemas/product.py
from datetime import datetime
from uuid import UUID
from typing import Optional, List
from pydantic import BaseModel


class ProductCreate(BaseModel):
    name: str
    slug: str
    description: Optional[str]
    short_description: Optional[str]
    sku: str
    price: float
    compare_price: Optional[float]
    is_active: bool = True
    is_featured: bool = False
    meta_title: Optional[str]
    meta_description: Optional[str]
    category_ids: Optional[List[UUID]] = []  # для зв’язку з категоріями


class ProductResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    description: Optional[str]
    short_description: Optional[str]
    sku: str
    price: float
    compare_price: Optional[float]
    is_active: bool
    is_featured: bool
    created_at: datetime

    class Config:
        orm_mode = True