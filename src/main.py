"""
Float Budget Enforcement API

Main entry point for the FastAPI application.
"""

from fastapi import FastAPI

from src.repositories.legacy_accounting import LegacyAccountingRepository
from src.services.budget_service import BudgetService
from src.middleware.budget_enforcement import BudgetEnforcementMiddleware

app = FastAPI(
    title="Float Budget Enforcement API",
    description="Technical Assessment: Budget Enforcement Engine",
    version="1.0.0"
)

# Initialize repository (singleton - simulates persistent database)
repository = LegacyAccountingRepository()

# Initialize budget service
# TODO: Uncomment once BudgetService is implemented
# budget_service = BudgetService(repository)

# Register middleware
# TODO: Uncomment once middleware is implemented
# app.add_middleware(BudgetEnforcementMiddleware, budget_service=budget_service)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "healthy", "service": "budget-enforcement"}


@app.get("/api/transaction")
async def process_transaction():
    """
    Sample transaction endpoint.
    
    If the middleware allows this request through, the team had sufficient budget.
    The actual transaction processing would happen here.
    """
    return {
        "status": "approved",
        "message": "Transaction processed successfully"
    }


@app.post("/api/transaction")
async def create_transaction(payload: dict = None):
    """
    Create a new transaction.
    
    The middleware will enforce budget limits before this endpoint is reached.
    """
    return {
        "status": "approved", 
        "message": "Transaction created successfully",
        "payload": payload
    }


@app.get("/api/budget/{team_id}")
async def get_budget(team_id: str):
    """
    Get the current budget for a team.
    
    Note: This endpoint bypasses the enforcement middleware for admin purposes.
    """
    # TODO: Implement once BudgetService is ready
    # budget = await budget_service.get_budget(team_id)
    # return {"team_id": team_id, "budget": budget}
    return {"team_id": team_id, "budget": "Not implemented"}
