# Webhook Receiver with Signature Validation
A FastAPI webhook receiver that validates HMAC-SHA256 signatures, prevents stale webhook requests, and processes payment status updates asynchronously.

## Tech Stack
- Python
- FastAPI
- Pydantic
- HMAC-SHA256
- Hashlib
- Asyncio
- BackgroundTasks
- Pytest
- HTTPX

## Project Structure

```text
webhook_receiver_task_C/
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
│   └── test_webhooks.py
│
├── requirements.txt
├── pytest.ini
└── README.md
```

## Key Files

- **`app/main.py`** — FastAPI webhook endpoint with signature validation, timestamp verification, and background task scheduling.
- **`app/schemas.py`** — Pydantic webhook request schema with validation for supported payment statuses.
- **`app/database.py`** — In-memory payment store for payment status and update timestamps, including duplicate update handling.
- **`app/services.py`** — HMAC-SHA256 signature generation, secure signature comparison, timestamp freshness validation, and payment update configuration.
- **`tests/test_webhooks.py`** — Tests for valid webhooks, invalid signatures, expired timestamps, and duplicate webhook requests.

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

**POST `/webhooks/payment-status`**

Example request:

```json
{
  "payment_id": "pay_10001",
  "status": "succeeded",
  "timestamp": 1714557600,
  "signature": "generated_hmac_signature"
}
```

Accepted payment statuses:
- `succeeded`
- `failed`
- `refunded`

## Implementation Notes

- Implemented HMAC-SHA256 signature generation and verification.
- Used `hmac.compare_digest()` for secure signature comparison.
- Rejected expired webhook requests using a five-minute timestamp validation window.
- Used FastAPI `BackgroundTasks` to process payment status updates after sending the webhook response.
- Implemented duplicate webhook handling to avoid unnecessary repeated updates.
- Used an in-memory payment store; no external database or payment gateway is required for this assignment.