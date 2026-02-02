"""
Legacy Accounting Repository

This simulates the slow legacy accounting system with ~100ms latency per operation.
DO NOT call this directly on every request - you must implement caching!

IMPORTANT: DO NOT MODIFY THIS FILE.
This class is provided as-is and must be used as specified.
"""

import asyncio
from typing import Dict


class LegacyAccountingRepository:
    """
    Legacy accounting repository that simulates a slow database.
    This has a simulated latency of ~100ms per operation.
    """

    def __init__(self):
        # In-memory storage for simulation purposes
        # In a real scenario, this would be a database
        self._budgets: Dict[str, float] = {
            "team_alpha": 10000.00,
            "team_beta": 5000.00,
            "team_gamma": 0.00,
            "team_delta": 100.00,
        }
        self._lock = asyncio.Lock()

    async def get_budget(self, team_id: str) -> float:
        """
        Gets the current budget for a team.
        Simulated latency: ~100ms
        """
        await asyncio.sleep(0.1)  # Simulate database latency

        async with self._lock:
            return self._budgets.get(team_id, 0.0)

    async def deduct_budget(self, team_id: str, amount: float) -> bool:
        """
        Deducts an amount from a team's budget.
        Simulated latency: ~100ms

        Returns:
            True if deduction was successful, False if insufficient budget
        """
        await asyncio.sleep(0.1)  # Simulate database latency

        async with self._lock:
            current = self._budgets.get(team_id, 0.0)
            if current < amount:
                return False
            self._budgets[team_id] = current - amount
            return True

    async def set_budget(self, team_id: str, amount: float) -> None:
        """
        Sets the budget for a team.
        Simulated latency: ~100ms
        """
        await asyncio.sleep(0.1)  # Simulate database latency

        async with self._lock:
            self._budgets[team_id] = amount

    async def add_budget(self, team_id: str, amount: float) -> float:
        """
        Adds to a team's budget and returns the new balance.
        Simulated latency: ~100ms
        """
        await asyncio.sleep(0.1)  # Simulate database latency

        async with self._lock:
            current = self._budgets.get(team_id, 0.0)
            new_balance = current + amount
            self._budgets[team_id] = new_balance
            return new_balance
