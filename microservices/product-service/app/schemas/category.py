# microservices/product-service/app/schemas/category.py
from uuid import UUID
from typing import Optional
from pydantic import BaseModel


class CategoryCreate(BaseModel):
    name: str
    slug: str
    parent_id: Optional[UUID]
    description: Optional[str]
    image_url: Optional[str]
    is_active: bool = True


class CategoryResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    parent_id: Optional[UUID]
    description: Optional[str]
    image_url: Optional[str]
    is_active: bool

    class Config:
        orm_mode = True