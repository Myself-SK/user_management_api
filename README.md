# Project Commands

Run all commands from the repository root unless noted otherwise.

## Setup

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install development dependencies (this also installs the runtime dependencies):

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Run the API

Start the development server with automatic reload:

```bash
cd application
uvicorn main:app --reload
```

Open:

- API docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Users endpoint: http://127.0.0.1:8000/users/

Stop the server with `Ctrl+C`.

To use a custom host or port:

```bash
cd application
uvicorn main:app --reload --host 0.0.0.0 --port 8080
```

To use a database URL other than the default SQLite file:

```bash
USER_MANAGEMENT_DATABASE_URL="sqlite:///sql_app.db" uvicorn main:app --reload
```

## Tests

Run the complete test suite:

```bash
python -m pytest
```

Run a test file:

```bash
python -m pytest tests/test_api.py
```

Run a single test:

```bash
python -m pytest tests/test_api.py::test_create_user
```

Run tests with verbose output:

```bash
python -m pytest -v
```

## Format the Code

Apply Black formatting to the application and tests:

```bash
python -m black application tests
```

Sort imports:

```bash
python -m isort application tests
```

Format imports and code together:

```bash
python -m isort application tests
python -m black application tests
```

Check formatting without modifying files:

```bash
python -m black --check application tests
python -m isort --check-only application tests
```

## Type Checking

Run mypy on the application package:

```bash
python -m mypy application
```

## Full Validation

Run formatting checks, type checking, and tests:

```bash
python -m black --check application tests
python -m isort --check-only application tests
python -m mypy application
python -m pytest
```
