# microservices/product-service/app/events/base.py
from uuid import UUID
from datetime import datetime
from typing import Dict, Any
from pydantic import BaseModel


class Event(BaseModel):
    event_id: str
    event_type: str
    timestamp: datetime
    data: Dict[str, Any]

    def dict(self, *args, **kwargs):
        return super().dict(*args, **kwargs)