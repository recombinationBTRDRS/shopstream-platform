# microservices/user-service/tests/test_user_service.py
import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool
import asyncio
from unittest.mock import AsyncMock

from app.main import app
from app.core.database import get_database, Base
from app.dependencies import get_auth_service, get_redis
from app.services.auth import AuthService

# Test database URL (use in-memory SQLite for tests)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Test engine and session
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestSessionLocal = async_sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def override_get_database():
    async with TestSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

async def override_get_redis():
    return None  # No Redis in tests

async def override_get_auth_service():
    return AuthService(None)

# Override dependencies
app.dependency_overrides[get_database] = override_get_database
app.dependency_overrides[get_redis] = override_get_redis
app.dependency_overrides[get_auth_service] = override_get_auth_service

@pytest_asyncio.fixture(scope="session")
async def setup_database():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"

@pytest.mark.asyncio
async def test_register_user(setup_database):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        user_data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "TestPass123",
            "first_name": "Test",
            "last_name": "User"
        }
        response = await ac.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 201
        assert response.json()["email"] == user_data["email"]
        assert response.json()["username"] == user_data["username"]

@pytest.mark.asyncio
async def test_register_duplicate_user(setup_database):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        user_data = {
            "email": "duplicate@example.com",
            "username": "duplicate",
            "password": "TestPass123"
        }
        # First registration should succeed
        response1 = await ac.post("/api/v1/auth/register", json=user_data)
        assert response1.status_code == 201
        
        # Second registration should fail
        response2 = await ac.post("/api/v1/auth/register", json=user_data)
        assert response2.status_code == 409

@pytest.mark.asyncio
async def test_login_user(setup_database):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # First register a user
        user_data = {
            "email": "login@example.com",
            "username": "loginuser",
            "password": "TestPass123"
        }
        await ac.post("/api/v1/auth/register", json=user_data)
        
        # Then try to login
        login_data = {
            "username": "login@example.com",
            "password": "TestPass123"
        }
        response = await ac.post("/api/v1/auth/login", data=login_data)
        assert response.status_code == 200
        assert "access_token" in response.json()
        assert "refresh_token" in response.json()

@pytest.mark.asyncio
async def test_login_invalid_credentials(setup_database):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        login_data = {
            "username": "nonexistent@example.com",
            "password": "WrongPassword123"
        }
        response = await ac.post("/api/v1/auth/login", data=login_data)
        assert response.status_code == 401

@pytest.mark.asyncio
async def test_password_validation():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        user_data = {
            "email": "weak@example.com",
            "username": "weakpass",
            "password": "weak"  # Too short and no uppercase/digit
        }
        response = await ac.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == 422  # Validation error