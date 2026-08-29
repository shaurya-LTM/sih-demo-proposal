"""
Prompt Parser Service
Extracts structured data from natural language prompts using rule-based NLP
"""

import re
from typing import Dict, List, Tuple, Optional
from models.schemas import NormalizedInput, CategoryEnum, RiskLevel, BusinessSize


class PromptParser:
    """Rule-based prompt parser for extracting business parameters"""

    # Category keywords mapping
    CATEGORY_KEYWORDS = {
        CategoryEnum.AGRICULTURE: ["agriculture", "farming", "farm", "crop", "agricultural"],
        CategoryEnum.DAIRY: ["dairy", "milk", "cattle", "cow", "buffalo", "dairy farm"],
        CategoryEnum.MANUFACTURING: ["manufacturing", "factory", "production", "manufacture", "plant"],
        CategoryEnum.SERVICES: ["service", "services", "consultancy", "consulting"],
        CategoryEnum.FOOD_PROCESSING: ["food processing", "food", "processing", "packaged food"],
        CategoryEnum.RETAIL: ["retail", "shop", "store", "mart", "outlet"],
        CategoryEnum.LOGISTICS: ["logistics", "transport", "transportation", "delivery", "courier"]
    }

    # Risk keywords
    RISK_KEYWORDS = {
        RiskLevel.LOW: ["low risk", "safe", "conservative", "minimal risk"],
        RiskLevel.MEDIUM: ["medium risk", "moderate", "balanced"],
        RiskLevel.HIGH: ["high risk", "aggressive", "risky"]
    }

    # Business size keywords
    SIZE_KEYWORDS = {
        BusinessSize.SMALL: ["small", "micro", "tiny", "small-scale"],
        BusinessSize.MEDIUM: ["medium", "mid-sized", "moderate"],
        BusinessSize.LARGE: ["large", "big", "large-scale"]
    }

    # Indian cities and states mapping (subset)
    LOCATION_STATE_MAP = {
        "mumbai": "Maharashtra", "pune": "Maharashtra", "nagpur": "Maharashtra",
        "delhi": "Delhi", "new delhi": "Delhi",
        "bangalore": "Karnataka", "bengaluru": "Karnataka", "mysore": "Karnataka",
        "hyderabad": "Telangana",
        "chennai": "Tamil Nadu", "coimbatore": "Tamil Nadu",
        "kolkata": "West Bengal",
        "ahmedabad": "Gujarat", "surat": "Gujarat",
        "jaipur": "Rajasthan", "udaipur": "Rajasthan",
        "lucknow": "Uttar Pradesh", "kanpur": "Uttar Pradesh", "varanasi": "Uttar Pradesh",
        "chandigarh": "Punjab", "ludhiana": "Punjab",
        "bhopal": "Madhya Pradesh", "indore": "Madhya Pradesh",
        "patna": "Bihar",
        "bhubaneswar": "Odisha",
        "thiruvananthapuram": "Kerala", "kochi": "Kerala",
        "guwahati": "Assam",
        "ranchi": "Jharkhand",
        "raipur": "Chhattisgarh",
        "dehradun": "Uttarakhand",
        "shimla": "Himachal Pradesh",
        "srinagar": "Jammu and Kashmir"
    }

    def parse(self, prompt: str) -> Tuple[Optional[NormalizedInput], List[str], float]:
        """
        Parse natural language prompt and extract parameters

        Returns:
            - NormalizedInput if successful (may have optional fields missing)
            - List of missing required parameters
            - Confidence score (0.0 to 1.0)
        """
        prompt_lower = prompt.lower()

        # Extract parameters
        budget = self._extract_budget(prompt_lower)
        category = self._extract_category(prompt_lower)
        location, state = self._extract_location(prompt_lower)
        time_horizon = self._extract_time_horizon(prompt_lower)

        # Extract optional parameters
        revenue = self._extract_revenue(prompt_lower)
        cost = self._extract_cost(prompt_lower)
        risk_level = self._extract_risk_level(prompt_lower)
        land_available = self._extract_land_availability(prompt_lower)
        business_size = self._extract_business_size(prompt_lower)

        # Identify missing required parameters
        missing = []
        if budget is None:
            missing.append("budget")
        if category is None:
            missing.append("category")
        if location is None:
            missing.append("location")
        if time_horizon is None:
            missing.append("time_horizon_years")

        # Calculate confidence score
        total_params = 4  # Required params
        found_params = 4 - len(missing)
        confidence = found_params / total_params

        # If we have all required params, create NormalizedInput
        if not missing:
            normalized = NormalizedInput(
                budget=budget,
                category=category,
                location=location,
                time_horizon_years=time_horizon,
                revenue=revenue,
                cost=cost,
                risk_level=risk_level,
                land_available=land_available,
                business_size=business_size,
                state=state
            )
            return normalized, [], confidence

        return None, missing, confidence

    def _extract_budget(self, prompt: str) -> Optional[float]:
        """Extract budget/investment amount"""
        # Patterns for Indian currency
        patterns = [
            r'₹\s*(\d+(?:\.\d+)?)\s*(?:lakh|lac)',  # ₹5 lakh
            r'₹\s*(\d+(?:\.\d+)?)\s*(?:crore|cr)',  # ₹1 crore
            r'₹\s*(\d+(?:,\d+)*)',  # ₹500000
            r'(?:rs\.?|inr)\s*(\d+(?:\.\d+)?)\s*(?:lakh|lac)',  # Rs. 5 lakh
            r'(?:rs\.?|inr)\s*(\d+(?:\.\d+)?)\s*(?:crore|cr)',  # Rs. 1 crore
            r'(\d+(?:\.\d+)?)\s*(?:lakh|lac)',  # 5 lakh
            r'(\d+(?:\.\d+)?)\s*(?:crore|cr)',  # 1 crore
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt, re.IGNORECASE)
            if match:
                amount = float(match.group(1).replace(',', ''))
                if 'crore' in pattern or 'cr' in pattern:
                    return amount * 10000000  # 1 crore = 10 million
                elif 'lakh' in pattern or 'lac' in pattern:
                    return amount * 100000  # 1 lakh = 100k
                else:
                    return amount

        return None

    def _extract_category(self, prompt: str) -> Optional[CategoryEnum]:
        """Extract business category"""
        for category, keywords in self.CATEGORY_KEYWORDS.items():
            for keyword in keywords:
                if keyword in prompt:
                    return category
        return None

    def _extract_location(self, prompt: str) -> Tuple[Optional[str], Optional[str]]:
        """Extract location and derive state"""
        # Look for "near X" or "in X" patterns
        patterns = [
            r'(?:near|in|at|around)\s+([a-z\s]+?)(?:\s|,|\.|\?|$)',
        ]

        for pattern in patterns:
            matches = re.finditer(pattern, prompt)
            for match in matches:
                potential_location = match.group(1).strip()
                # Check if it's in our city map
                if potential_location in self.LOCATION_STATE_MAP:
                    state = self.LOCATION_STATE_MAP[potential_location]
                    return potential_location.title(), state

        # Fallback: check if any known city is mentioned anywhere
        for city, state in self.LOCATION_STATE_MAP.items():
            if city in prompt:
                return city.title(), state

        return None, None

    def _extract_time_horizon(self, prompt: str) -> Optional[int]:
        """Extract time horizon in years"""
        patterns = [
            r'(\d+)\s*(?:year|yr)',  # 5 years
            r'(?:over|in)\s*(\d+)\s*(?:year|yr)',  # over 5 years
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt)
            if match:
                return int(match.group(1))

        # Default to 5 years if not specified
        return 5

    def _extract_revenue(self, prompt: str) -> Optional[float]:
        """Extract expected revenue"""
        patterns = [
            r'revenue\s*₹\s*(\d+(?:\.\d+)?)\s*(?:lakh|lac)',
            r'revenue\s*₹\s*(\d+(?:\.\d+)?)\s*(?:crore|cr)',
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt, re.IGNORECASE)
            if match:
                amount = float(match.group(1))
                if 'crore' in pattern:
                    return amount * 10000000
                elif 'lakh' in pattern:
                    return amount * 100000

        return None

    def _extract_cost(self, prompt: str) -> Optional[float]:
        """Extract expected cost"""
        patterns = [
            r'cost\s*₹\s*(\d+(?:\.\d+)?)\s*(?:lakh|lac)',
            r'cost\s*₹\s*(\d+(?:\.\d+)?)\s*(?:crore|cr)',
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt, re.IGNORECASE)
            if match:
                amount = float(match.group(1))
                if 'crore' in pattern:
                    return amount * 10000000
                elif 'lakh' in pattern:
                    return amount * 100000

        return None

    def _extract_risk_level(self, prompt: str) -> Optional[RiskLevel]:
        """Extract risk tolerance"""
        for risk, keywords in self.RISK_KEYWORDS.items():
            for keyword in keywords:
                if keyword in prompt:
                    return risk
        return None

    def _extract_land_availability(self, prompt: str) -> Optional[bool]:
        """Extract land availability"""
        if any(keyword in prompt for keyword in ["have land", "own land", "land available"]):
            return True
        if any(keyword in prompt for keyword in ["no land", "without land", "need land"]):
            return False
        return None

    def _extract_business_size(self, prompt: str) -> Optional[BusinessSize]:
        """Extract business size"""
        for size, keywords in self.SIZE_KEYWORDS.items():
            for keyword in keywords:
                if keyword in prompt:
                    return size
        return None


# Global instance
prompt_parser = PromptParser()
