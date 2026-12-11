
import os
import hmac
import hashlib
import time

from fastapi import HTTPException

from app.database import update_payment

SECRET_KEY = "a9f3c7e2b8d14f6095a1c3e7b2d8f406"


def generate_signature(payment_id, status, timestamp):
    message = f"{payment_id}{status}{timestamp}"

    signature = hmac.new(
        SECRET_KEY.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    return signature


def verify_signature(payment_id, status, timestamp, received_signature):
    expected_signature = generate_signature(
        payment_id,
        status,
        timestamp
    )

    if not hmac.compare_digest(
        expected_signature,
        received_signature
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature"
        )


def verify_timestamp(timestamp):
    current_timestamp = int(time.time())

    # Reject timestamps older than 5 minutes
    if current_timestamp - timestamp > 300:
        raise HTTPException(
            status_code=401,
            detail="Webhook timestamp expired"
        )

    # Reject timestamps more than 5 minutes in the future
    if timestamp - current_timestamp > 300:
        raise HTTPException(
            status_code=401,
            detail="Invalid future timestamp"
        )
