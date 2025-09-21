# microservices/product-service/app/routers/categories/routes.py
from fastapi import APIRouter, Depends
from typing import List

from app.schemas import CategoryCreate, CategoryResponse
from app.dependencies import get_db
from sqlalchemy.ext.asyncio import AsyncSession

from .queries import get_all_categories
from .commands import create_category_command

router = APIRouter()


@router.get("/categories", response_model=List[CategoryResponse])
async def list_categories(db: AsyncSession = Depends(get_db)):
    return await get_all_categories(db)


@router.post("/categories", response_model=CategoryResponse)
async def create_category(
    category_data: CategoryCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_category_command(category_data, db)