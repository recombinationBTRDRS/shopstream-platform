# microservices/product-service/app/events/publisher.py
import json
from typing import Union
from app.events.base import Event

# Наприклад, RabbitMQ, Kafka, Redis Streams — тут stub
async def publish_event(event: Union[Event, dict]):
    payload = event.dict() if isinstance(event, Event) else event
    # Тут має бути реальна публікація, наприклад:
    # await redis.xadd("events", {"data": json.dumps(payload)})
    print(f"[EVENT] Published: {json.dumps(payload)}")