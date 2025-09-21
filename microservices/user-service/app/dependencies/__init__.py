# microservices/user-service/app/dependencies/__init__.py
from .auth import get_current_user, get_auth_service
from .cache import get_redis
from .messaging import get_rabbitmq_connection  # якщо використовується

__all__ = [
    "get_current_user",
    "get_auth_service",
    "get_redis",
    "get_rabbitmq_connection"
]