# Setup Instructions

## Prerequisites

- Python 3.12 or higher
- pip or poetry for package management

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tests

```bash
# Run all tests
pytest -v

# Run with coverage
pytest --cov=src -v

# Run specific test file
pytest tests/test_budget_service.py -v
```

### 4. Run the API

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

### 5. Test the API

```bash
# Health check
curl http://localhost:8000/

# Transaction with budget (should succeed once implemented)
curl -H "X-Team-Id: team_alpha" -H "X-Transaction-Amount: 50.00" http://localhost:8000/api/transaction

# Transaction with no budget (should return 402 once implemented)
curl -H "X-Team-Id: team_gamma" -H "X-Transaction-Amount: 50.00" http://localhost:8000/api/transaction
```

## Project Structure

```
float-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI entry point
│   ├── services/
│   │   ├── __init__.py
│   │   └── budget_service.py            # TODO: Implement
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── budget_enforcement.py        # TODO: Implement
│   └── repositories/
│       ├── __init__.py
│       └── legacy_accounting.py         # PROVIDED - DO NOT MODIFY
├── tests/
│   ├── __init__.py
│   ├── test_budget_service.py           # TODO: Implement tests
│   └── test_budget_middleware.py        # TODO: Implement tests
├── requirements.txt
├── README.md
└── SETUP.md
```

## Troubleshooting

### Import Errors

Make sure you're running from the project root directory:
```bash
cd float-backend-assessment
pytest -v
```

### Async Test Issues

Ensure pytest-asyncio is installed and tests are marked properly:
```python
@pytest.mark.asyncio
async def test_something():
    ...
```

## Tips

1. **Start with tests** - Implement the test cases first to understand the requirements
2. **Use asyncio.Lock** - Python's asyncio.Lock can help with concurrency control
3. **Think about caching** - A dictionary with team_id keys can serve as a simple cache
4. **Fire-and-forget for DB writes** - Use `asyncio.create_task()` for async DB persistence
