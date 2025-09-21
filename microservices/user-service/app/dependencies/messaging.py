# microservices/user-service/app/dependencies/messaging.py
import aio_pika
from app.core.settings import settings

async def get_rabbitmq_connection() -> aio_pika.RobustConnection:
    return await aio_pika.connect_robust(settings.rabbitmq_url)