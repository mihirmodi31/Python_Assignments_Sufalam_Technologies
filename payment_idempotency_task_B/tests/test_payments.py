
import pytest

from httpx import AsyncClient, ASGITransport

from app.main import app
from app.database import db
from app import services

import asyncio


MERCHANT_ID = "550e8400-e29b-41d4-a716-446655440000"
CUSTOMER_ID = "550e8400-e29b-41d4-a716-446655440001"

VALID_PAYLOAD = {
    "amount": 120.50,
    "currency": "USD",
    "merchant_id": MERCHANT_ID,
    "customer_id": CUSTOMER_ID
}


@pytest.fixture(autouse=True)
def reset_database():

    db.idempotency_store.clear()
    db.payment_counter = 10000
    services.payment_lock = asyncio.Lock()


@pytest.fixture
async def client():

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:

        yield client


@pytest.mark.asyncio
async def test_successful_payment(client):

    response = await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers={"Idempotency-Key": "payment-123"}
    )

    assert response.status_code == 200
    assert response.json()["payment_id"] == "pay_10001"
    assert response.json()["status"] == "pending"


@pytest.mark.asyncio
async def test_duplicate_request_returns_cached_response(client):

    headers = {"Idempotency-Key": "payment-123"}

    first_response = await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers=headers
    )

    second_response = await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers=headers
    )

    assert first_response.json() == second_response.json()


@pytest.mark.asyncio
async def test_processor_called_only_once(client, monkeypatch):

    call_count = 0

    original_processor = services.mock_payment_processor

    async def mock_processor(payment_data):

        nonlocal call_count
        call_count += 1

        return await original_processor(payment_data)

    monkeypatch.setattr(
        services,
        "mock_payment_processor",
        mock_processor
    )

    headers = {"Idempotency-Key": "payment-456"}

    await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers=headers
    )

    await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers=headers
    )

    assert call_count == 1


@pytest.mark.asyncio
async def test_concurrent_duplicate_requests(client, monkeypatch):

    call_count = 0

    original_processor = services.mock_payment_processor

    async def mock_processor(payment_data):

        nonlocal call_count
        call_count += 1

        return await original_processor(payment_data)

    monkeypatch.setattr(
        services,
        "mock_payment_processor",
        mock_processor
    )

    headers = {"Idempotency-Key": "payment-concurrent"}

    first, second = await asyncio.gather(
        client.post(
            "/payments/submit",
            json=VALID_PAYLOAD,
            headers=headers
        ),
        client.post(
            "/payments/submit",
            json=VALID_PAYLOAD,
            headers=headers
        )
    )

    assert first.json() == second.json()
    assert call_count == 1


@pytest.mark.asyncio
async def test_invalid_currency(client):

    payload = VALID_PAYLOAD.copy()
    payload["currency"] = "XYZX"

    response = await client.post(
        "/payments/submit",
        json=payload,
        headers={"Idempotency-Key": "payment-currency"}
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_invalid_merchant_uuid(client):

    payload = VALID_PAYLOAD.copy()
    payload["merchant_id"] = "invalid-uuid"

    response = await client.post(
        "/payments/submit",
        json=payload,
        headers={"Idempotency-Key": "payment-uuid"}
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_zero_amount(client):

    payload = VALID_PAYLOAD.copy()
    payload["amount"] = 0

    response = await client.post(
        "/payments/submit",
        json=payload,
        headers={"Idempotency-Key": "payment-zero"}
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_negative_amount(client):

    payload = VALID_PAYLOAD.copy()
    payload["amount"] = -100

    response = await client.post(
        "/payments/submit",
        json=payload,
        headers={"Idempotency-Key": "payment-negative"}
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_missing_idempotency_key(client):

    response = await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD
    )

    assert response.status_code == 400


@pytest.mark.asyncio
async def test_same_key_different_payload(client):

    headers = {"Idempotency-Key": "payment-reused"}

    await client.post(
        "/payments/submit",
        json=VALID_PAYLOAD,
        headers=headers
    )

    different_payload = VALID_PAYLOAD.copy()
    different_payload["amount"] = 200

    response = await client.post(
        "/payments/submit",
        json=different_payload,
        headers=headers
    )

    assert response.status_code == 409
