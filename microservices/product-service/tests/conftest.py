# tests/conftest.py

import pytest
from shared.dependencies.database import DatabaseManager, Base
from sqlalchemy.ext.asyncio import AsyncEngine

TEST_DB_URL = "postgresql+asyncpg://test_user:test_pass@localhost:5432/test_db"

@pytest.fixture(scope="session")
def test_db_manager() -> DatabaseManager:
    return DatabaseManager(TEST_DB_URL)

@pytest.fixture(scope="function", autouse=True)
async def setup_test_db(test_db_manager: DatabaseManager):
    # Створити таблиці перед кожним тестом
    async with test_db_manager.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # Очистити після кожного тесту
    async with test_db_manager.engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)