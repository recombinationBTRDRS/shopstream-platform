# microservices/product-service/app/events/product.py
from datetime import datetime
from app.events.base import Event


class ProductCreatedEvent(Event):
    def __init__(self, event_id: str, data: dict):
        super().__init__(
            event_id=event_id,
            event_type="product.created",
            timestamp=datetime.utcnow(),
            data=data
        )