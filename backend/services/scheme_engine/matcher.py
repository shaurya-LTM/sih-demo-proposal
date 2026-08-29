"""
Scheme Matcher Engine
Matches, evaluates eligibility, and ranks government schemes
"""

import json
import os
from typing import List, Dict, Any, Tuple
from models.schemas import SchemeAnalysis, Scheme, NormalizedInput


class SchemeEngine:
    """Evaluate and rank government schemes for the business profile"""

    def __init__(self):
        # Load schemes
        data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
        schemes_path = os.path.join(data_dir, "schemes.json")

        with open(schemes_path, "r") as f:
            self.schemes = json.load(f)["schemes"]

    def analyze_schemes(self, normalized_input: NormalizedInput) -> SchemeAnalysis:
        """
        Evaluate and match all schemes in database

        Returns:
        - List of matched Scheme objects (eligibility evaluated) sorted by match score
        - Overall scheme match score for recommendation engine
        """
        matched_list = []

        for scheme_data in self.schemes:
            # Check eligibility
            eligibility_met, match_score = self.evaluate_eligibility(scheme_data, normalized_input)

            # Map category logic: Check if related
            is_related = self._check_category_relation(scheme_data["category"], normalized_input.category.value)

            # Keep schemes that match category OR are Central government schemes with general eligibility
            if is_related or scheme_data["state"] == "Central":
                matched_list.append(Scheme(
                    id=scheme_data["id"],
                    name=scheme_data["name"],
                    category=scheme_data["category"],
                    state=scheme_data["state"],
                    description=scheme_data["description"],
                    benefits=scheme_data["benefits"],
                    investment_min=scheme_data["investment_min"],
                    investment_max=scheme_data["investment_max"],
                    match_score=round(match_score, 2),
                    eligibility_met=eligibility_met
                ))

        # Sort by match score (descending)
        matched_list.sort(key=lambda x: (x.eligibility_met, x.match_score), reverse=True)

        # Filter: keep schemes that are eligible
        eligible_schemes = [s for s in matched_list if s.eligibility_met]

        # Calculate representative scheme score (average of top 5 scheme match scores, or 0 if none)
        top_schemes = eligible_schemes[:5]
        if top_schemes:
            scheme_score = sum(s.match_score for s in top_schemes) / len(top_schemes)
        else:
            scheme_score = 0.0

        return SchemeAnalysis(
            eligible_schemes=eligible_schemes,
            scheme_score=round(scheme_score, 2),
            total_schemes_matched=len(eligible_schemes)
        )

    def evaluate_eligibility(self, scheme: Dict[str, Any], normalized_input: NormalizedInput) -> Tuple[bool, float]:
        """
        Assess if user is eligible for scheme and calculate suitability/match score

        Criteria:
        - State Match (30%): State same or Central
        - Category Match (30%): Deep relation profile
        - Budget/Investment Match (40%): User budget within limits
        """
        score = 0.0

        # State Match
        state_match = False
        if scheme["state"] == "Central":
            score += 25.0
            state_match = True
        elif normalized_input.state and scheme["state"].lower() == normalized_input.state.lower():
            score += 30.0
            state_match = True

        # Category Match
        cat_match = False
        if scheme["category"] == normalized_input.category.value:
            score += 30.0
            cat_match = True
        elif self._check_category_relation(scheme["category"], normalized_input.category.value):
            score += 20.0
            cat_match = True

        # Investment Match
        budget = normalized_input.budget
        inv_min = scheme["investment_min"]
        inv_max = scheme["investment_max"]

        if inv_min <= budget <= inv_max:
            score += 40.0
        elif budget < inv_min:
            ratio = budget / inv_min
            score += 40.0 * ratio * 0.5
        else:
            ratio = inv_max / budget
            score += 40.0 * ratio * 0.7

        # Eligibility: Category Match AND state matching AND budget reasonable
        is_eligible = cat_match and state_match and (budget >= inv_min * 0.75)

        return is_eligible, score

    def _check_category_relation(self, scheme_cat: str, input_cat: str) -> bool:
        """Check if categories are matching or related"""
        if scheme_cat == input_cat:
            return True

        relations = {
            "Dairy": ["Agriculture", "Food Processing"],
            "Agriculture": ["Dairy", "Food Processing"],
            "Food Processing": ["Agriculture", "Dairy"],
            "Retail": ["Services"],
            "Logistics": ["Services", "Manufacturing"],
            "Services": ["Retail", "Logistics"],
            "Manufacturing": ["Logistics"]
        }

        return input_cat in relations.get(scheme_cat, []) or scheme_cat in relations.get(input_cat, [])


# Global instance
scheme_engine = SchemeEngine()
