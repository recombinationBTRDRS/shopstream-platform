# microservices/product-service/app/routers/categories/commands.py
import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Category
from app.schemas import CategoryCreate, CategoryResponse
from app.events import Event, publish_event
from datetime import datetime


async def create_category_command(
    category_data: CategoryCreate,
    db: AsyncSession
) -> CategoryResponse:
    db_category = Category(**category_data.dict())
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)

    # Публікація події
    event = Event(
        event_id=str(uuid.uuid4()),
        event_type="category.created",
        timestamp=datetime.utcnow(),
        data={"category_id": str(db_category.id), "name": db_category.name}
    )
    await publish_event(event)

    return CategoryResponse.from_orm(db_category)
