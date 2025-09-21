# microservices/product-service/app/models/__init__.py
from .product import Product, ProductImage, Inventory
from .category import Category

__all__ = [
    "Product",
    "ProductImage",
    "Inventory",
    "Category"
]
