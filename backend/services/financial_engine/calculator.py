"""
Financial Engine
Performs deterministic financial calculations based on business assumptions
"""

import json
import os
from typing import Dict, Any, Optional
from models.schemas import FinancialMetrics, NormalizedInput


class FinancialEngine:
    """Calculate financial metrics using deterministic formulas"""

    def __init__(self):
        # Load financial assumptions
        data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
        assumptions_path = os.path.join(data_dir, "financial_assumptions.json")

        with open(assumptions_path, "r") as f:
            data = json.load(f)
            self.assumptions = data["assumptions"]
            self.default = data["default_fallback"]

    def calculate_metrics(self, normalized_input: NormalizedInput) -> FinancialMetrics:
        """
        Calculate complete financial metrics

        Formulas:
        - Annual Revenue = Budget * revenue_per_lakh (from assumptions)
        - Annual Cost = Budget * cost_per_lakh (from assumptions)
        - Annual Profit = Annual Revenue - Annual Cost
        - Total Profit = Annual Profit * Time Horizon
        - ROI = (Total Profit / Investment) * 100
        - Payback = Investment / Annual Profit
        - Financial Score = Weighted combination of normalized metrics
        """
        budget = normalized_input.budget
        category = normalized_input.category.value
        time_horizon = normalized_input.time_horizon_years

        # Get assumptions for this category
        assumptions = self._get_assumptions(category)

        # If user provided revenue and cost, use them; otherwise calculate
        if normalized_input.revenue and normalized_input.cost:
            annual_revenue = normalized_input.revenue
            annual_cost = normalized_input.cost
        else:
            # Calculate based on budget (converted to lakhs)
            budget_lakhs = budget / 100000
            annual_revenue = budget_lakhs * assumptions["revenue_per_lakh"] * 100000
            annual_cost = budget_lakhs * assumptions["cost_per_lakh"] * 100000

        # Calculate profit metrics
        annual_profit = annual_revenue - annual_cost
        total_profit = annual_profit * time_horizon

        # Calculate ROI
        roi_percentage = (total_profit / budget) * 100 if budget > 0 else 0

        # Calculate payback period
        payback_years = budget / annual_profit if annual_profit > 0 else 999

        # Calculate financial score (0-100)
        financial_score = self._calculate_financial_score(
            roi_percentage=roi_percentage,
            payback_years=payback_years,
            annual_profit=annual_profit,
            budget=budget,
            assumptions=assumptions
        )

        return FinancialMetrics(
            investment=budget,
            annual_revenue=round(annual_revenue, 2),
            annual_cost=round(annual_cost, 2),
            annual_profit=round(annual_profit, 2),
            total_profit=round(total_profit, 2),
            roi_percentage=round(roi_percentage, 2),
            payback_years=round(payback_years, 2),
            financial_score=round(financial_score, 2)
        )

    def _get_assumptions(self, category: str) -> Dict[str, float]:
        """Get financial assumptions for a category"""
        # Check if category exists
        if category in self.assumptions:
            # Use the first subcategory as default for the category
            subcategories = self.assumptions[category]
            first_subcat = list(subcategories.values())[0]
            return first_subcat

        return self.default

    def _calculate_financial_score(
        self,
        roi_percentage: float,
        payback_years: float,
        annual_profit: float,
        budget: float,
        assumptions: Dict[str, float]
    ) -> float:
        """
        Calculate financial viability score (0-100)

        Factors:
        - ROI Score (40%): Higher ROI = better
        - Payback Score (30%): Shorter payback = better
        - Profitability Score (20%): Higher profit margin = better
        - Risk Adjustment (10%): Lower risk = better
        """
        # ROI Score (normalize to 0-100, assuming 200% ROI = 100 score)
        roi_score = min(100, (roi_percentage / 200) * 100)

        # Payback Score (normalize to 0-100, assuming 2 years = 100, 10 years = 0)
        payback_score = max(0, 100 - ((payback_years - 2) / 8) * 100)

        # Profitability Score (profit margin percentage)
        profit_margin = (annual_profit / budget) * 100 if budget > 0 else 0
        profitability_score = min(100, profit_margin * 2)  # 50% margin = 100 score

        # Risk Adjustment (from assumptions)
        risk_factor = assumptions.get("risk_factor", 1.0)
        risk_score = max(0, 100 - ((risk_factor - 0.5) / 1.5) * 100)

        # Weighted combination
        financial_score = (
            roi_score * 0.40 +
            payback_score * 0.30 +
            profitability_score * 0.20 +
            risk_score * 0.10
        )

        return max(0, min(100, financial_score))


# Global instance
financial_engine = FinancialEngine()
