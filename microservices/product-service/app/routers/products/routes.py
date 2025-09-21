# microservices/product-service/app/routers/products/routes.py
from fastapi import APIRouter, Depends, Query
from typing import List

from app.schemas import ProductCreate, ProductResponse, CurrentUser
from app.dependencies import get_db, get_redis, get_search_service
from app.dependencies.auth import get_current_admin_user
from sqlalchemy.ext.asyncio import AsyncSession
import aioredis

from .queries import get_products_query
from .commands import create_product_command

router = APIRouter()


@router.get("/products", response_model=List[ProductResponse])
async def get_products(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    category: str = Query(None),
    min_price: float = Query(None, ge=0),
    max_price: float = Query(None, ge=0),
    search: str = Query(None),
    db: AsyncSession = Depends(get_db),
    cache: aioredis.Redis = Depends(get_redis),
    search_service = Depends(get_search_service)
):
    return await get_products_query(page, size, category, min_price, max_price, search, db, cache, search_service)


@router.post("/products", response_model=ProductResponse)
async def create_product(
    product_data: ProductCreate,
    db: AsyncSession = Depends(get_db),
    search_service = Depends(get_search_service),
    current_user: CurrentUser = Depends(get_current_admin_user)
):
    return await create_product_command(product_data, db, search_service, current_user)