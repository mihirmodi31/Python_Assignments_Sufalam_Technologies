
from datetime import datetime, timezone

payment_store = {}


def update_payment(payment_id: str, status: str):
    existing_payment = payment_store.get(payment_id)

    # Avoid unnecessary updates for duplicate webhooks
    if existing_payment and existing_payment["status"] == status:
        return

    payment_store[payment_id] = {
        "payment_id": payment_id,
        "status": status,
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
