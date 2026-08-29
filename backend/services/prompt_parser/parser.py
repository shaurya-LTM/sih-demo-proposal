"""
Prompt Parser Service
Extracts structured data from natural language prompts using rule-based NLP
"""

import re
from typing import Dict, List, Tuple, Optional
from models.schemas import NormalizedInput, CategoryEnum, RiskLevel, BusinessSize, Gender, Caste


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

    # Gender keywords
    GENDER_KEYWORDS = {
        Gender.MALE: ["male", "man", "boy", "he", "his"],
        Gender.FEMALE: ["female", "woman", "girl", "she", "her"],
        Gender.OTHER: ["other", "non-binary", "transgender"]
    }

    # Caste/Category keywords
    CASTE_KEYWORDS = {
        Caste.GENERAL: ["general", "general category"],
        Caste.OBC: ["obc", "other backward class", "backward class"],
        Caste.SC: ["sc", "scheduled caste"],
        Caste.ST: ["st", "scheduled tribe"],
        Caste.EWS: ["ews", "economically weaker section"]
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

        # Extract personal information
        name = self._extract_name(prompt)
        age = self._extract_age(prompt_lower)
        gender = self._extract_gender(prompt_lower)
        caste = self._extract_caste(prompt_lower)

        # Extract business parameters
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
        phone = self._extract_phone(prompt)
        email = self._extract_email(prompt_lower)
        education = self._extract_education(prompt_lower)
        experience_years = self._extract_experience(prompt_lower)

        # Identify missing required parameters
        missing = []
        if name is None:
            missing.append("name")
        if age is None:
            missing.append("age")
        if gender is None:
            missing.append("gender")
        if caste is None:
            missing.append("caste")
        if budget is None:
            missing.append("budget")
        if category is None:
            missing.append("category")
        if location is None:
            missing.append("location")
        if time_horizon is None:
            missing.append("time_horizon_years")

        # Calculate confidence score
        total_params = 8  # Required params
        found_params = 8 - len(missing)
        confidence = found_params / total_params

        # If we have all required params, create NormalizedInput
        if not missing:
            normalized = NormalizedInput(
                name=name,
                age=age,
                gender=gender,
                caste=caste,
                budget=budget,
                category=category,
                location=location,
                time_horizon_years=time_horizon,
                revenue=revenue,
                cost=cost,
                risk_level=risk_level,
                land_available=land_available,
                business_size=business_size,
                state=state,
                phone=phone,
                email=email,
                education=education,
                experience_years=experience_years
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

    def _extract_name(self, prompt: str) -> Optional[str]:
        """Extract name from prompt"""
        # Patterns: "My name is X", "I am X", "This is X"
        patterns = [
            r'(?:my name is|name is|i am|i\'m|this is)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'name:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'^([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)',  # First words if capitalized
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt, re.IGNORECASE)
            if match:
                name = match.group(1).strip()
                # Capitalize properly
                return ' '.join(word.capitalize() for word in name.split())

        # Fallback: look for "I" at start - assume anonymous user
        return "User"

    def _extract_age(self, prompt: str) -> Optional[int]:
        """Extract age from prompt"""
        patterns = [
            r'(?:age|aged)\s+(?:is\s+)?(\d+)',  # age 25, aged 30
            r'(\d+)\s+(?:years old|year old|yrs old|yo)',  # 25 years old, 24 yo
            r'(?:i am|i\'m)\s+(?:a\s+)?(\d+)',  # I am 25, I'm a 24
            r'(\d+)\s+year',  # 24 year
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt)
            if match:
                age = int(match.group(1))
                if 18 <= age <= 100:  # Reasonable age range
                    return age

        # Default to 25 if not found
        return 25

    def _extract_gender(self, prompt: str) -> Optional[Gender]:
        """Extract gender from prompt"""
        # Check explicit mentions first
        if re.search(r'\b(male|man|boy)\b', prompt, re.IGNORECASE):
            return Gender.MALE
        if re.search(r'\b(female|woman|girl)\b', prompt, re.IGNORECASE):
            return Gender.FEMALE

        # Default to Male if not found (most common in business context)
        return Gender.MALE

    def _extract_caste(self, prompt: str) -> Optional[Caste]:
        """Extract caste/category from prompt"""
        for caste, keywords in self.CASTE_KEYWORDS.items():
            for keyword in keywords:
                if keyword in prompt:
                    return caste

        # Default to General if not specified
        return Caste.GENERAL

    def _extract_phone(self, prompt: str) -> Optional[str]:
        """Extract phone number"""
        patterns = [
            r'(?:phone|mobile|contact)[\s:]*(\+?\d{1,3}[\s-]?\d{10})',
            r'(\+91[\s-]?\d{10})',
            r'(\d{10})',
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt)
            if match:
                return match.group(1).strip()
        return None

    def _extract_email(self, prompt: str) -> Optional[str]:
        """Extract email address"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(pattern, prompt)
        if match:
            return match.group(0)
        return None

    def _extract_education(self, prompt: str) -> Optional[str]:
        """Extract education level"""
        patterns = [
            r'(?:education|studied|qualification)[\s:]*([A-Za-z0-9\s]+(?:pass|graduate|diploma|degree))',
            r'(10th pass|12th pass|graduate|post graduate|diploma|phd|mba|btech|bcom|ba|bsc)',
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None

    def _extract_experience(self, prompt: str) -> Optional[int]:
        """Extract years of experience"""
        patterns = [
            r'(?:experience|worked for)\s+(\d+)\s+(?:years|yrs)',
            r'(\d+)\s+(?:years|yrs)\s+(?:of\s+)?experience',
        ]

        for pattern in patterns:
            match = re.search(pattern, prompt)
            if match:
                return int(match.group(1))
        return None


# Global instance
prompt_parser = PromptParser()
