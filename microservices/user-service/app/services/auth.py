# microservices/user-service/app/services/auth.py
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import NoResultFound
import redis.asyncio as redis
import secrets
import logging

from app.models.user import User
from app.core.settings import settings

logger = logging.getLogger(__name__)

class AuthService:
    def __init__(self, redis_client: Optional[redis.Redis] = None):
        self.pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        self.redis = redis_client
        self.SECRET_KEY = settings.jwt_secret_key
        self.ALGORITHM = settings.jwt_algorithm
        self.ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes
        self.REFRESH_TOKEN_EXPIRE_DAYS = settings.refresh_token_expire_days
    
    def hash_password(self, password: str) -> str:
        return self.pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return self.pwd_context.verify(plain_password, hashed_password)
    
    async def create_access_token(self, data: dict) -> str:
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(minutes=self.ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({
            "exp": expire, 
            "type": "access",
            "iat": datetime.now(timezone.utc),
            "jti": secrets.token_urlsafe(16)  # JWT ID для відстеження
        })
        return jwt.encode(to_encode, self.SECRET_KEY, algorithm=self.ALGORITHM)
    
    async def create_refresh_token(self, user_id: str) -> str:
        to_encode = {
            "sub": user_id, 
            "type": "refresh",
            "jti": secrets.token_urlsafe(16)
        }
        expire = datetime.now(timezone.utc) + timedelta(days=self.REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({
            "exp": expire,
            "iat": datetime.now(timezone.utc)
        })
        
        token = jwt.encode(to_encode, self.SECRET_KEY, algorithm=self.ALGORITHM)
        
        # Зберігаємо в Redis тільки якщо доступний
        if self.redis:
            try:
                await self.redis.setex(
                    f"refresh_token:{user_id}", 
                    timedelta(days=self.REFRESH_TOKEN_EXPIRE_DAYS), 
                    token
                )
            except Exception as e:
                logger.warning(f"Failed to store refresh token in Redis: {e}")
        
        return token
    
    async def verify_token(self, token: str, token_type: str = "access") -> Optional[dict]:
        try:
            payload = jwt.decode(token, self.SECRET_KEY, algorithms=[self.ALGORITHM])
            if payload.get("type") != token_type:
                return None
            return payload
        except JWTError as e:
            logger.warning(f"JWT verification failed: {e}")
            return None
    
    async def authenticate_user(self, db: AsyncSession, email: str, password: str) -> Optional[User]:
        try:
            result = await db.execute(select(User).where(User.email == email))
            user = result.scalar_one_or_none()
            
            if user and user.is_active and self.verify_password(password, user.password_hash):
                return user
            return None
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return None