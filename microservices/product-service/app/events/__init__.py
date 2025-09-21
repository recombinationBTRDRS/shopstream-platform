# microservices/product-service/app/events/__init__.py
from .base import Event
from .product import ProductCreatedEvent
from .publisher import publish_event

__all__ = [
    "Event",
    "ProductCreatedEvent",
    "publish_event"
]
