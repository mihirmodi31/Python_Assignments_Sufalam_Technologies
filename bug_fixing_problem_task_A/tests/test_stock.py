
import asyncio
import pytest
from app.database import AsyncDBClient


@pytest.mark.asyncio
async def test_concurrent_stock_update():

    db = AsyncDBClient()

    # Only one item available
    db.products[1]["stock"] = 1

    # Two customers purchase simultaneously
    results = await asyncio.gather(
        db.update_stock(1),
        db.update_stock(1)
    )

    # Only one purchase should succeed
    assert results.count(True) == 1

    # One purchase should fail
    assert results.count(False) == 1

    # Stock should never become negative
    assert db.products[1]["stock"] == 0


@pytest.mark.asyncio
async def test_insufficient_stock():

    db = AsyncDBClient()

    db.products[1]["stock"] = 0

    result = await db.update_stock(1)

    assert result is False
    assert db.products[1]["stock"] == 0
