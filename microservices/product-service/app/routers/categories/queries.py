# microservices/product-service/app/routers/categories/queries.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.models import Category
from app.schemas import CategoryResponse


async def get_all_categories(db: AsyncSession) -> List[CategoryResponse]:
    result = await db.execute(select(Category).where(Category.is_active == True))
    categories = result.scalars().all()
    return [CategoryResponse.from_orm(c) for c in categories]