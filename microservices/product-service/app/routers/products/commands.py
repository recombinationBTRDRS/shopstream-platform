# microservices/product-service/app/routers/products/commands.py
import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Product
from app.schemas import ProductCreate, ProductResponse, CurrentUser
from app.services.search import SearchService
from app.events import ProductCreatedEvent, publish_event


async def create_product_command(
    product_data: ProductCreate,
    db: AsyncSession,
    search_service: SearchService,
    current_user: CurrentUser
) -> ProductResponse:
    db_product = Product(**product_data.dict())
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)

    await search_service.index_product(db_product)

    event = ProductCreatedEvent(
        event_id=str(uuid.uuid4()),
        data={"product_id": str(db_product.id), "name": db_product.name}
    )
    await publish_event(event)

    return ProductResponse.from_orm(db_product)