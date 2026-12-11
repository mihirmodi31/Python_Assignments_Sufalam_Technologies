
import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.database import db


@pytest.fixture(autouse=True)
def reset_database():

    db.products = {
        1: {"id": 1, "name": "Laptop", "stock": 10},
        2: {"id": 2, "name": "Mobile", "stock": 5},
        3: {"id": 3, "name": "Keyboard", "stock": 0}
    }


@pytest.mark.asyncio
async def test_get_product():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        response = await client.get("/products/1")

        assert response.status_code == 200
        assert response.json()["name"] == "Laptop"


@pytest.mark.asyncio
async def test_product_not_found():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        response = await client.get("/products/100")

        assert response.status_code == 404


@pytest.mark.asyncio
async def test_successful_purchase():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/purchase",
            json={"product_id": 1}
        )

        assert response.status_code == 200
        assert response.json()["message"] == "Purchase successful"


@pytest.mark.asyncio
async def test_insufficient_stock():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/purchase",
            json={"product_id": 3}
        )

        assert response.status_code == 409


@pytest.mark.asyncio
async def test_invalid_purchase_request():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/purchase",
            json={"product_id": -1}
        )

        assert response.status_code == 422
