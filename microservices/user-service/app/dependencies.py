# microservices/user-service/app/dependencies.py
# Імпортуємо з модулів
from app.dependencies.auth import get_current_user, get_auth_service
from app.dependencies.cache import get_redis
# from app.dependencies.messaging import get_rabbitmq_connection  # якщо буде

# Для зручного імпорту в інших файлах
__all__ = [
    "get_current_user",
    "get_auth_service",
    "get_redis",
    # "get_rabbitmq_connection"
]

