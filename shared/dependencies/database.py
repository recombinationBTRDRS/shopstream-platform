# shared/dependencies/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from pydantic import BaseSettings
from contextlib import asynccontextmanager
import logging

logger = logging.getLogger(__name__)

# 1. Конфігурація через Pydantic
class Settings(BaseSettings):
    DATABASE_URL: str

    class Config:
        env_file = ".env"

# 2. Базовий клас для моделей
Base = declarative_base()

# 3. Менеджер бази даних
class DatabaseManager:
    def __init__(self, database_url: str):
        self.engine = create_async_engine(database_url, echo=False, future=True)
        self.async_session = async_sessionmaker(
            bind=self.engine, class_=AsyncSession, expire_on_commit=False
        )

    @asynccontextmanager
    async def get_session(self) -> AsyncSession:
        async with self.async_session() as session:
            try:
                yield session
            except Exception as e:
                logger.exception("Session error")
                raise

    async def dispose(self):
        """Закрити engine — корисно для тестів"""
        await self.engine.dispose()

# 4. Ініціалізація менеджера
settings = Settings()
db_manager = DatabaseManager(settings.DATABASE_URL)

# 5. Dependency для FastAPI
async def get_db() -> AsyncSession:
    async with db_manager.get_session() as session:
        yield session