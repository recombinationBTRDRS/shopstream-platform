# microservices/user-service/app/core/config/cors.py
from pydantic import BaseSettings
from typing import List

class CORSSettings(BaseSettings):
    allowed_origins: List[str] = ["*"]

    class Config:
        env_file = ".env"