"""
Pydantic Models for Request/Response Validation
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class CategoryEnum(str, Enum):
    AGRICULTURE = "Agriculture"
    MANUFACTURING = "Manufacturing"
    SERVICES = "Services"
    DAIRY = "Dairy"
    FOOD_PROCESSING = "Food Processing"
    RETAIL = "Retail"
    LOGISTICS = "Logistics"


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class BusinessSize(str, Enum):
    SMALL = "Small"
    MEDIUM = "Medium"
    LARGE = "Large"


class PromptParseRequest(BaseModel):
    prompt: str = Field(..., min_length=3)


class Gender(str, Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"


class Caste(str, Enum):
    GENERAL = "General"
    OBC = "OBC"
    SC = "SC"
    ST = "ST"
    EWS = "EWS"


class NormalizedInput(BaseModel):
    # Personal Information
    name: str
    age: int
    gender: Gender
    caste: Caste

    # Business Information
    budget: float
    category: CategoryEnum
    location: str
    time_horizon_years: int

    # Optional fields
    revenue: Optional[float] = None
    cost: Optional[float] = None
    risk_level: Optional[RiskLevel] = None
    land_available: Optional[bool] = None
    business_size: Optional[BusinessSize] = None
    state: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    education: Optional[str] = None
    experience_years: Optional[int] = None


class GuidedFormInput(BaseModel):
    budget: float
    category: CategoryEnum
    location: str
    time_horizon_years: int


class FinancialMetrics(BaseModel):
    investment: float
    annual_revenue: float
    annual_cost: float
    annual_profit: float
    total_profit: float
    roi_percentage: float
    payback_years: float
    financial_score: float


class Coordinates(BaseModel):
    latitude: float
    longitude: float


class Facility(BaseModel):
    name: str
    type: str
    distance_km: float
    coordinates: Coordinates


class GeoAnalysis(BaseModel):
    location: str
    state: str
    coordinates: Coordinates
    nearby_facilities: List[Facility]
    geo_score: float
    accessibility_rating: str


class Scheme(BaseModel):
    id: str
    name: str
    category: str
    state: str
    description: str
    benefits: str
    investment_min: float
    investment_max: float
    match_score: float
    eligibility_met: bool


class SchemeAnalysis(BaseModel):
    eligible_schemes: List[Scheme]
    scheme_score: float
    total_schemes_matched: int


class RecommendationCategory(str, Enum):
    HIGHLY_SUITABLE = "Highly Suitable"
    SUITABLE = "Suitable"
    NEEDS_EVALUATION = "Needs Evaluation"
    NOT_RECOMMENDED = "Not Recommended"


class Explanation(BaseModel):
    reasons: List[str]
    strengths: List[str]
    weaknesses: List[str]
    next_steps: List[str]


class Recommendation(BaseModel):
    overall_score: float
    category: RecommendationCategory
    confidence_score: float
    explanation: Explanation
    financial_weight: float = 0.40
    geo_weight: float = 0.25
    scheme_weight: float = 0.35


class FullAnalysisResponse(BaseModel):
    normalized_input: NormalizedInput
    financial_analysis: FinancialMetrics
    geo_analysis: GeoAnalysis
    scheme_analysis: SchemeAnalysis
    recommendation: Recommendation


class PromptParseResponse(BaseModel):
    normalized_input: Optional[NormalizedInput] = None
    missing_parameters: List[str]
    confidence: float