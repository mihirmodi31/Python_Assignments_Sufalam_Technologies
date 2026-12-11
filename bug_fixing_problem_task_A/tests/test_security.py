
import pytest
from app.database import AsyncDBClient


@pytest.mark.asyncio
async def test_normal_product_search():

    db = AsyncDBClient()

    result = await db.search_product("Laptop")

    assert len(result) == 1
    assert result[0]["name"] == "Laptop"


@pytest.mark.asyncio
async def test_sql_injection_input():

    db = AsyncDBClient()

    malicious_input = "' OR '1'='1"

    result = await db.search_product(malicious_input)

    # Malicious input must not return all products
    assert result == []


@pytest.mark.asyncio
async def test_search_does_not_return_all_products():

    db = AsyncDBClient()

    result = await db.search_product("Mobile")

    assert len(result) == 1
    assert result[0]["name"] == "Mobile"
