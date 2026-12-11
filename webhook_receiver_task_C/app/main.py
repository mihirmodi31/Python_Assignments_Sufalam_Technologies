
from fastapi import FastAPI, BackgroundTasks

from app.schemas import WebhookRequest
from app.services import verify_signature, verify_timestamp
from app.database import update_payment

app = FastAPI(title="Webhook Receiver API")


@app.post("/webhooks/payment-status")
async def receive_payment_webhook(
    payload: WebhookRequest,
    background_tasks: BackgroundTasks
):
    # 1. Validate signature FIRST
    verify_signature(
        payload.payment_id,
        payload.status,
        payload.timestamp,
        payload.signature
    )

    # 2. Validate timestamp freshness
    verify_timestamp(payload.timestamp)

    # 3. Schedule payment update in background
    background_tasks.add_task(
        update_payment,
        payload.payment_id,
        payload.status
    )

    # 4. Return response
    return {
        "message": "Webhook received successfully"
    }
