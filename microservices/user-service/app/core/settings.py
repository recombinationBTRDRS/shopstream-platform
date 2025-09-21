# microservices/user-service/app/core/settings.py
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional, List

class Settings(BaseSettings):
    # Database
    database_url: str
    database_url_sync: Optional[str] = None  # Для Alembic

    # JWT
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    jwt_issuer: str = Field(..., env="JWT_ISSUER")
    jwt_audience: List[str] = Field(..., env="JWT_AUDIENCE")

    # Redis
    redis_url: str = "redis://localhost:6379"

    # App
    app_name: str = "User Service"
    debug: bool = False

    # CORS
    allowed_origins: List[str] = ["*"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()