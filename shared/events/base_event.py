# shared/events/base_event.py
from pydantic import BaseModel
from datetime import datetime
from typing import Any, Dict

class BaseEvent(BaseModel):
    event_id: str
    event_type: str
    timestamp: datetime
    data: Dict[str, Any]
    
class UserCreatedEvent(BaseEvent):
    event_type: str = "user.created"
    
class OrderCreatedEvent(BaseEvent):
    event_type: str = "order.created"
