# Payment Submission with Idempotency
A FastAPI payment submission API implementing idempotency, request validation, and concurrency handling to prevent duplicate payment processing.

## Tech Stack
- Python
- FastAPI
- Pydantic v2
- Asyncio
- Pycountry
- Pytest
- HTTPX

## Project Structure

```text
payment_idempotency_task_B/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── database.py
│   └── services.py
│
├── tests/
│   ├── __init__.py
│   └── test_payments.py
│
├── requirements.txt
├── pytest.ini
└── README.md
```

## Key Files

- **`app/main.py`** — FastAPI application exposing the payment submission endpoint and handling request validation errors.
- **`app/schemas.py`** — Pydantic payment request schema with amount, ISO 4217 currency, and UUID validation.
- **`app/database.py`** — In-memory payment store for idempotency keys, request payloads, response payloads, timestamps, and payment ID generation.
- **`app/services.py`** — Payment submission logic, mock payment processor, duplicate request detection, and concurrent request handling.
- **`tests/test_payments.py`** — Tests for successful payments, duplicate requests, concurrent requests, invalid inputs, and idempotency key conflicts.

## Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```

Run automated tests:

```bash
pytest -v
```

Application:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

**POST `/payments/submit`**

Required header:

```text
Idempotency-Key: unique-request-key
```

Example request:

```json
{
  "amount": 120.50,
  "currency": "USD",
  "merchant_id": "550e8400-e29b-41d4-a716-446655440000",
  "customer_id": "550e8400-e29b-41d4-a716-446655440001"
}
```

## Implementation Notes

- Implemented idempotency using an in-memory store.
- Returned cached responses for repeated requests with the same key and payload.
- Rejected reuse of an existing key with a different payload using HTTP 409.
- Used `asyncio.Lock()` to prevent concurrent duplicate processing within a single application process.
- Implemented an asynchronous mock payment processor.
- No external database or payment gateway is required for this assignment.