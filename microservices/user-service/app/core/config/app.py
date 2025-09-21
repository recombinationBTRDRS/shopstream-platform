# microservices/user-service/app/core/config/app.py
from pydantic import BaseSettings

class AppSettings(BaseSettings):
    app_name: str = "User Service"
    debug: bool = False

    class Config:
        env_file = ".env"
