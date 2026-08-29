"""
Normalization Service
Standardizes and validates inputs from various sources (prompt, guided form)
"""

from models.schemas import NormalizedInput, GuidedFormInput
from services.prompt_parser import prompt_parser


class NormalizationService:
    """Normalize inputs to canonical schema"""

    def normalize_from_prompt(self, prompt: str):
        """Parse natural language prompt and return normalized input"""
        normalized, missing, confidence = prompt_parser.parse(prompt)
        return normalized, missing, confidence

    def normalize_from_form(self, form_input: GuidedFormInput) -> NormalizedInput:
        """Convert guided form input to normalized schema"""
        # Direct mapping since form already has structure
        return NormalizedInput(
            budget=form_input.budget,
            category=form_input.category,
            location=form_input.location,
            time_horizon_years=form_input.time_horizon_years,
            revenue=form_input.revenue,
            cost=form_input.cost,
            risk_level=form_input.risk_level,
            land_available=form_input.land_available,
            business_size=form_input.business_size,
            state=None  # Will be resolved by geo engine
        )


# Global instance
normalization_service = NormalizationService()
