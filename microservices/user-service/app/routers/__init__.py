# microservices/user-service/app/routers/__init__.py

from fastapi import APIRouter

from .auth import router as auth_router

router = APIRouter()

# Додаємо маршрути аутентифікації
router.include_router(auth_router)