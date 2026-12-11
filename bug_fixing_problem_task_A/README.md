# Bug Fixing & Debugging
An asynchronous FastAPI application demonstrating bug fixes, race-condition prevention, SQL injection prevention, input validation, and error handling.

## Tech Stack
- Python
- FastAPI
- Asyncio
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
bug_fixing_problem_task_A/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   └── services.py
│
├── tests/
│   ├── test_database.py
│   ├── test_stock.py
│   ├── test_security.py
│   └── test_api.py
│
├── requirements.txt
├── pytest.ini
└── README.md
```

## Key Files

- **`app/main.py`** — FastAPI application with product retrieval, purchase, and product search endpoints.
- **`app/database.py`** — Asynchronous in-memory database client with thread-safe stock updates and parameterized-query demonstration.
- **`app/schemas.py`** — Pydantic request schemas with product ID and quantity validation.
- **`app/services.py`** — Business logic for product retrieval, stock validation, purchases, and secure product searching.
- **`tests/test_database.py`** — Tests for asynchronous database operations.
- **`tests/test_stock.py`** — Tests for stock updates and concurrent purchase handling.
- **`tests/test_security.py`** — Tests for input validation and SQL injection prevention demonstration.
- **`tests/test_api.py`** — Tests for API endpoints and HTTP responses.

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

## Implementation Notes

- Used `asyncio.Lock()` to prevent race conditions during stock updates.
- Used parameterized-query handling to demonstrate SQL injection prevention.
- Implemented asynchronous database operations and proper HTTP error handling.
- Used an in-memory mock database; no external database configuration is required.