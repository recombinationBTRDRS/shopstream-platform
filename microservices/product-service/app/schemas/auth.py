# microservices/product-service/app/schemas/auth.py
from pydantic import BaseModel, EmailStr
from uuid import UUID
from enum import Enum


class UserRole(str, Enum):
    admin = "admin"
    user = "user"
    manager = "manager"


class CurrentUser(BaseModel):
    id: UUID
    email: EmailStr
    role: UserRole
