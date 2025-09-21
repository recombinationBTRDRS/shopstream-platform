# microservices/product-service/app/schemas/__init__.py
from .product import ProductCreate, ProductResponse
from .category import CategoryCreate, CategoryResponse
from .auth import CurrentUser, UserRole

__all__ = [
    "ProductCreate",
    "ProductResponse",
    "CategoryCreate",
    "CategoryResponse",
    "CurrentUser",
    "UserRole"
]