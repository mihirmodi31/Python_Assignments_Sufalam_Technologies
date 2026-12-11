
from pydantic import BaseModel, Field


class PurchaseRequest(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(default=1, gt=0)
