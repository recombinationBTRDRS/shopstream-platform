# shared/schemas/auth.py
from pydantic import BaseModel, EmailStr
from uuid import UUID

class CurrentUser(BaseModel):
    id: UUID
    email: EmailStr
    role: str

    class Config:
        orm_mode = True