# microservices/user-service/app/core/config/database.py
from pydantic import BaseSettings
from typing import Optional

class DatabaseSettings(BaseSettings):
    database_url: str
    database_url_sync: Optional[str] = None  # Для Alembic

    class Config:
        env_file = ".env"