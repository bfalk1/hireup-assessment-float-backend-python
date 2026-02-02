"""
Budget Enforcement Middleware

TODO: Implement this middleware to enforce budget limits on every request.

Requirements:
- Intercept every HTTP request
- If team has budget: Deduct the amount and allow request to proceed
- If team has insufficient budget: Return 402 Payment Required
- Must handle concurrency (race conditions)
- Must add less than 20ms latency
"""

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import PlainTextResponse

from src.services.budget_service import BudgetService


class BudgetEnforcementMiddleware(BaseHTTPMiddleware):
    """
    Middleware that enforces budget limits on every transaction request.
    
    Expected headers:
    - X-Team-Id: The team identifier
    - X-Transaction-Amount: The transaction amount (float)
    """

    def __init__(self, app, budget_service: BudgetService):
        super().__init__(app)
        self._budget_service = budget_service

    async def dispatch(self, request: Request, call_next) -> Response:
        """
        Process the request and enforce budget limits.
        
        TODO: Implement the middleware:
        - Extract team_id from X-Team-Id header
        - Extract amount from X-Transaction-Amount header
        - Call budget_service.try_deduct_budget() to deduct budget
        - Return 402 if insufficient budget
        - Allow request to proceed if budget deducted
        - Handle missing headers appropriately
        """
        # TODO: Implement budget enforcement
        
        # For now, just pass through
        response = await call_next(request)
        return response
