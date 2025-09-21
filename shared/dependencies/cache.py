# shared/dependencies/cache.py
import aioredis
from pydantic import BaseSettings

class CacheSettings(BaseSettings):
    REDIS_URL: str

    class Config:
        env_file = ".env"

cache_settings = CacheSettings()
_redis = None

async def get_redis():
    global _redis
    if _redis is None:
        _redis = aioredis.from_url(cache_settings.REDIS_URL)
    yield _redis