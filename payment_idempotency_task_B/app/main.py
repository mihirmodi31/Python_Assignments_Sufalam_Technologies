
from fastapi import FastAPI, Header, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from pydantic import ValidationError

from app.schemas import PaymentRequest
from app.services import submit_payment


app = FastAPI(title="Payment Idempotency API")


# Return 400 for invalid request data
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):

    return JSONResponse(
        status_code=400,
        content={"detail": "Invalid request data"}
    )


@app.post("/payments/submit")
async def create_payment(
    payment: PaymentRequest,
    idempotency_key: str = Header(
        ...,
        alias="Idempotency-Key",
        min_length=1
    )
):

    # Convert Pydantic model into dictionary
    payment_data = payment.model_dump(mode="json")

    response = await submit_payment(
        idempotency_key,
        payment_data
    )

    return response
