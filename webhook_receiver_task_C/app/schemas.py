
from pydantic import BaseModel
from typing import Literal


class WebhookRequest(BaseModel):
    payment_id: str
    status: Literal["succeeded", "failed", "refunded"]
    timestamp: int
    signature: str
