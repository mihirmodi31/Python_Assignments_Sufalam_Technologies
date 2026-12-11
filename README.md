# Python Backend Assignments

A collection of three independent Python FastAPI assignments demonstrating asynchronous programming, API security, payment processing, idempotency, webhook validation, and automated testing.

## Projects

### 1. Bug Fixing & Debugging
An asynchronous FastAPI application demonstrating bug fixes, race-condition prevention, SQL injection prevention, input validation, and error handling.

**Folder:** `bug_fixing_problem_task_A/`

### 2. Payment Submission with Idempotency
A FastAPI payment submission API implementing idempotency, request validation, and concurrency handling to prevent duplicate payment processing.

**Folder:** `payment_idempotency_task_B/`

### 3. Webhook Receiver with Signature Validation
A FastAPI webhook receiver that validates HMAC-SHA256 signatures, prevents stale webhook requests, and processes payment status updates asynchronously.

**Folder:** `webhook_receiver_task_C/`

## Tech Stack

- Python
- FastAPI
- Pydantic
- Asyncio
- HMAC-SHA256
- Pytest
- HTTPX
- Pycountry

## Repository Structure

```text
Python_Assignments/
│
├── bug_fixing_project_task_A/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
│
├── payment_idempotency_task_B/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   ├── pytest.ini
│   └── README.md
│
├── webhook_receiver_task_C/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   ├── pytest.ini
│   └── README.md
│
└── .gitignore
```

## Running the Projects

Each project is independent and has its own virtual environment, dependencies, and setup instructions.

Navigate to the respective project folder and follow the setup instructions provided in its README.md file.

## Testing

Automated tests are implemented using Pytest.

Run the following command from the respective project directory:

```bash
pytest -v
```

## Implementation Notes

- All three assignments use in-memory data storage for demonstration purposes.
- No external database configuration is required.
- Payment processing is simulated using a mock payment processor.
- Webhook signature validation uses HMAC-SHA256.
- Each project includes independent API endpoints and automated tests.