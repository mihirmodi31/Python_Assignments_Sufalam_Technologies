
import asyncio

from fastapi import HTTPException

from app.database import db


# Protect payment processing against concurrent duplicate requests
payment_lock = asyncio.Lock()


# Mock external payment processor
async def mock_payment_processor(payment_data):

    await asyncio.sleep(0.1)

    payment_id = db.generate_payment_id()

    return {
        "payment_id": payment_id,
        "status": "pending"
    }


async def submit_payment(idempotency_key, payment_data):

    async with payment_lock:

        # 1. Check existing idempotency key
        existing_payment = db.get_payment(idempotency_key)

        if existing_payment:

            # Reject same key with different request payload
            if existing_payment["request_payload"] != payment_data:
                raise HTTPException(
                    status_code=409,
                    detail="Idempotency key already used with different payload"
                )

            # Return cached response
            return existing_payment["response_payload"]

        # 2. Process new payment
        response = await mock_payment_processor(payment_data)

        # 3. Save request and response
        db.save_payment(
            idempotency_key,
            payment_data,
            response
        )

        return response
