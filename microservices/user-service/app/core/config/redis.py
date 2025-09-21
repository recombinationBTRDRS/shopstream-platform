# microservices/user-service/app/core/config/redis.py
from pydantic import BaseSettings

class RedisSettings(BaseSettings):
    redis_url: str = "redis://localhost:6379"

    class Config:
        env_file = ".env"