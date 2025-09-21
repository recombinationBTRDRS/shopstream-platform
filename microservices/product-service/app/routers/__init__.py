# microservices/product-service/app/routers/__init__.py
from fastapi import APIRouter
from app.routers.products import router as products_router
from app.routers.categories import router as categories_router

router = APIRouter()
router.include_router(products_router)
router.include_router(categories_router)
