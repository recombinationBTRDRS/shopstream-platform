# microservices/user-service/app/core/dependencies.py
from app.core.database import db

async def get_db():
    async with db.get_async_session() as session:
        yield session