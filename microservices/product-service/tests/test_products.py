# tests/test_products.py

import pytest
from app.models import Product

@pytest.mark.asyncio
async def test_create_product(test_db_manager):
    async with test_db_manager.get_session() as session:
        product = Product(name="Test", price=100)
        session.add(product)
        await session.commit()

        result = await session.get(Product, product.id)
        assert result.name == "Test"