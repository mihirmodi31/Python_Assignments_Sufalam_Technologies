
from pydantic import BaseModel, Field, field_validator
from uuid import UUID
from decimal import Decimal
import pycountry


class PaymentRequest(BaseModel):

    amount: Decimal = Field(gt=0)
    currency: str
    merchant_id: UUID
    customer_id: UUID

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, value):

        value = value.upper()

        if len(value) != 3 or pycountry.currencies.get(alpha_3=value) is None:
            raise ValueError("Invalid currency code")

        return value
