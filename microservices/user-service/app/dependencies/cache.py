# microservices/user-service/app/dependencies/cache.py
import redis.asyncio as redis
from typing import Optional
from app.core.settings import settings

async def get_redis() -> Optional[redis.Redis]:
    try:
        redis_client = redis.from_url(settings.redis_url, decode_responses=True)
        await redis_client.ping()
        return redis_client
    except Exception:
        return None