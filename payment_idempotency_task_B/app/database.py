
from datetime import datetime, timezone


class PaymentDB:

    def __init__(self):

        self.idempotency_store = {}

        self.payment_counter = 10000

    def get_payment(self, idempotency_key):

        return self.idempotency_store.get(idempotency_key)

    def save_payment(
        self,
        idempotency_key,
        request_payload,
        response_payload
    ):

        self.idempotency_store[idempotency_key] = {
            "idempotency_key": idempotency_key,
            "request_payload": request_payload,
            "response_payload": response_payload,
            "created_at": datetime.now(timezone.utc)
        }

    def generate_payment_id(self):

        self.payment_counter += 1

        return f"pay_{self.payment_counter}"


db = PaymentDB()
