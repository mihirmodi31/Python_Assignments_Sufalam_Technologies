
import pytest
from app.database import AsyncDBClient


@pytest.fixture
def db():
    return AsyncDBClient()


@pytest.mark.asyncio
async def test_get_product(db):

    product = await db.get_product(1)

    assert product is not None
    assert product["name"] == "Laptop"


@pytest.mark.asyncio
async def test_missing_product(db):

    product = await db.get_product(100)

    assert product is None


@pytest.mark.asyncio
async def test_async_function_returns_actual_result(db):

    result = await db.get_product(1)

    assert isinstance(result, dict)
    assert not hasattr(result, "__await__")
