# microservices/product-service/app/dependencies/auth.py
from fastapi import Depends, HTTPException, status
from app.schemas.auth import CurrentUser
from app.utils.jwt import decode_jwt  # твоя утиліта для декодування токена треба буде розыбратися

async def get_current_admin_user(token: str = Depends(...)) -> CurrentUser:
    payload = decode_jwt(token)
    
    if not payload or payload.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    
    return CurrentUser(
        id=payload["sub"],
        email=payload["email"],
        role=payload["role"]
    )