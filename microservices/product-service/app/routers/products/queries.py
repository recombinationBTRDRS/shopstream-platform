# microservices/product-service/app/routers/products/queries.py
import json
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import aioredis

from app.models import Product
from app.schemas import ProductResponse
from app.services.search import SearchService


async def get_products_query(
    page: int,
    size: int,
    category: Optional[str],
    min_price: Optional[float],
    max_price: Optional[float],
    search: Optional[str],
    db: AsyncSession,
    cache: aioredis.Redis,
    search_service: SearchService
) -> List[ProductResponse]:
    cache_key = f"products:{page}:{size}:{category}:{min_price}:{max_price}:{search}"
    cached_result = await cache.get(cache_key)
    if cached_result:
        return json.loads(cached_result)

    if search or category or min_price or max_price:
        categories = [category] if category else None
        es_result = await search_service.search_products(
            query=search,
            categories=categories,
            min_price=min_price,
            max_price=max_price,
            page=page,
            size=size
        )
        product_ids = [hit["_id"] for hit in es_result["hits"]["hits"]]
        result = await db.execute(select(Product).where(Product.id.in_(product_ids)))
        products = result.scalars().all()
    else:
        result = await db.execute(
            select(Product)
            .where(Product.is_active == True)
            .offset((page - 1) * size)
            .limit(size)
            .order_by(Product.created_at.desc())
        )
        products = result.scalars().all()

    response = [ProductResponse.from_orm(p).dict() for p in products]
    await cache.setex(cache_key, 300, json.dumps(response))
    return response