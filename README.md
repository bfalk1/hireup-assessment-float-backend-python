# Technical Assessment: Senior Backend Developer (Python/FastAPI)

**Project:** The Budget Enforcement Engine  
**Role:** Senior Backend Developer  
**Tech Stack:** Python 3.12, FastAPI, pytest  
**Focus:** Concurrency, Performance Optimization, Middleware Architecture, System Design

---

## Getting Started

Clone this repository:
```bash
git clone [REPO_URL]
cd float-backend-assessment
```

See `SETUP.md` for detailed setup instructions.

---

## 1. Scenario & Context

You are a Senior Backend Engineer at Float. We're scaling our spend management platform and need to enforce real-time budget limits for corporate cards.

**The Problem:** We currently rely on a legacy accounting system to track team budgets. It's reliable but slow (~100ms latency per read/write). We need a high-performance middleware layer that enforces spending limits in real-time before transactions are approved.

**The "Ask" from Leadership:**
> "Build a robust budget enforcement engine that checks if a team has sufficient budget before approving a transaction. If a team hits their limit, block the transaction immediately with a 402 Payment Required. This system must handle hundreds of concurrent transactions without race conditions (overdraft) and must add less than 20ms of latency to the pipeline."

---

## 2. Technical Requirements

### A. The Middleware (The Gatekeeper)
Create a FastAPI middleware component (`BudgetEnforcementMiddleware`).
- Intercept every transaction request
- If the team has budget: Deduct the amount and allow the request
- If the team has insufficient budget: Return `402 Payment Required`

### B. The Concurrency Challenge (Race Conditions)
**Scenario:** A team has $100 remaining budget. They submit 10 parallel transactions of $100 each simultaneously.

**Requirement:** Only ONE transaction must succeed. The other 9 must fail.

**Constraint:** You cannot rely solely on the database for this check due to latency. You must implement a strategy to handle this "overdraft" problem efficiently (e.g., locking, atomic operations, or optimistic concurrency).

### C. Performance (The 20ms Limit)
The provided `LegacyAccountingRepository` has a simulated latency of 100ms. You must call this repository as minimally as possible while ensuring eventual consistency.

### D. Testing (Critical)
You must implement comprehensive unit tests:
- **Test 1:** `test_deduct_budget_returns_false_when_insufficient_funds`
- **Test 2:** `test_concurrent_transactions_only_one_succeeds` (10 concurrent $100 transactions with $100 budget = 1 success, 9 failures)

---

## 3. Project Structure

```
float-backend-assessment/
├── src/
│   ├── __init__.py
│   ├── main.py                          # FastAPI app entry point
│   ├── services/
│   │   ├── __init__.py
│   │   ├── budget_service.py            # TODO: Implement
│   │   └── team_service.py              # TODO: Implement (optional)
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

---

## 4. What You Need to Implement

### BudgetService (`src/services/budget_service.py`)
**Status:** Currently raises `NotImplementedError`

**Task:** Implement `try_deduct_budget(team_id: str, amount: float) -> bool`

**Requirements:**
- Implement caching to avoid 100ms database calls
- Add concurrency control (locking/atomic operations)
- Ensure < 20ms latency
- Return `True` if budget deducted, `False` if insufficient funds

### BudgetEnforcementMiddleware (`src/middleware/budget_enforcement.py`)
**Status:** Needs implementation

**Task:** Implement the middleware

**Requirements:**
- Extract `team_id` from `X-Team-Id` header
- Extract `amount` from `X-Transaction-Amount` header
- Call `BudgetService.try_deduct_budget()`
- Return `402 Payment Required` if insufficient budget
- Allow request to proceed if budget deducted

### Tests (`tests/`)
**Status:** Test files provided with stubs

**Task:** Implement all test methods

**Requirements:**
- `test_deduct_budget_returns_false_when_insufficient_funds`
- `test_concurrent_transactions_only_one_succeeds`
- Middleware tests for blocking/allowing requests

---

## 5. Provided Code (DO NOT MODIFY)

### `LegacyAccountingRepository` (`src/repositories/legacy_accounting.py`)
```python
# This simulates your slow legacy system
# DO NOT MODIFY THIS FILE

class LegacyAccountingRepository:
    async def get_budget(self, team_id: str) -> float:
        """Gets current budget. Simulated 100ms latency."""
        
    async def deduct_budget(self, team_id: str, amount: float) -> bool:
        """Deducts from budget. Simulated 100ms latency."""
        
    async def set_budget(self, team_id: str, amount: float) -> None:
        """Sets budget. Simulated 100ms latency."""
```

### Test Teams (pre-seeded data)
- `team_alpha`: $10,000 budget
- `team_beta`: $5,000 budget
- `team_gamma`: $0 budget (should always return 402)
- `team_delta`: $100 budget (for concurrency test)

---

## 6. Success Criteria

Your implementation is complete when:
- [ ] All tests implemented and passing (`pytest`)
- [ ] `BudgetService.try_deduct_budget()` fully implemented
- [ ] Middleware registered and working
- [ ] API blocks teams with $0 budget (returns 402)
- [ ] Concurrency test passes: 10 x $100 transactions with $100 budget = 1 success, 9 failures
- [ ] Response time < 20ms (caching prevents 100ms database calls)

---

## 7. Testing

### Run Tests
```bash
pytest -v
```

### Test the API
```bash
# Start the API
uvicorn src.main:app --reload

# Test with a team that has budget
curl -H "X-Team-Id: team_alpha" -H "X-Transaction-Amount: 50.00" http://localhost:8000/api/transaction

# Test with a team that has no budget (should return 402)
curl -H "X-Team-Id: team_gamma" -H "X-Transaction-Amount: 50.00" http://localhost:8000/api/transaction
```

---

## 8. Evaluation Criteria

We're looking for:
1. **Correctness** - Does the concurrency test pass?
2. **Performance** - Is latency under 20ms after cache warm-up?
3. **Code Quality** - Clean, readable, well-organized
4. **Testing** - Comprehensive tests that verify requirements
5. **Architecture** - Sensible separation of concerns

---

## Questions?

If anything is unclear, make reasonable assumptions and document them. We're more interested in your problem-solving approach than perfect requirements interpretation.

Good luck! 🚀
