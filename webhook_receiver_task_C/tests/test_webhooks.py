
import time
import pytest
import httpx

from app.main import app
from app.database import payment_store
from app.services import generate_signature


@pytest.fixture(autouse=True)
def reset_payment_store():
    payment_store.clear()


@pytest.fixture
async def client():
    transport = httpx.ASGITransport(app=app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as test_client:
        yield test_client


def create_payload(
    payment_id="pay_10001",
    status="succeeded",
    timestamp=None
):
    if timestamp is None:
        timestamp = int(time.time())

    signature = generate_signature(
        payment_id,
        status,
        timestamp
    )

    return {
        "payment_id": payment_id,
        "status": status,
        "timestamp": timestamp,
        "signature": signature
    }


# Test 1: Valid webhook
@pytest.mark.asyncio
async def test_valid_webhook(client):
    payload = create_payload()

    response = await client.post(
        "/webhooks/payment-status",
        json=payload
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Webhook received successfully"

    assert payment_store["pay_10001"]["status"] == "succeeded"


# Test 2: Invalid signature
@pytest.mark.asyncio
async def test_invalid_signature(client):
    payload = create_payload()
    payload["signature"] = "invalid_signature"

    response = await client.post(
        "/webhooks/payment-status",
        json=payload
    )

    assert response.status_code == 401
    assert "pay_10001" not in payment_store


# Test 3: Expired timestamp
@pytest.mark.asyncio
async def test_expired_timestamp(client):
    old_timestamp = int(time.time()) - 600

    payload = create_payload(timestamp=old_timestamp)

    response = await client.post(
        "/webhooks/payment-status",
        json=payload
    )

    assert response.status_code == 401
    assert "pay_10001" not in payment_store


# Test 4: Duplicate webhook
@pytest.mark.asyncio
async def test_duplicate_webhook(client):
    payload = create_payload()

    first_response = await client.post(
        "/webhooks/payment-status",
        json=payload
    )

    first_updated_at = payment_store["pay_10001"]["updated_at"]

    second_response = await client.post(
        "/webhooks/payment-status",
        json=payload
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    assert len(payment_store) == 1
    assert payment_store["pay_10001"]["status"] == "succeeded"

    # Duplicate should not unnecessarily change the record
    assert payment_store["pay_10001"]["updated_at"] == first_updated_at
