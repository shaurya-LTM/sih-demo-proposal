"""
Pydantic Models for Request/Response Validation
"""

from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict, Any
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
    prompt: str = Field(..., min_length=10, description="Natural language prompt from user")


class NormalizedInput(BaseModel):
    budget: float = Field(..., gt=0, description="Budget in INR")
    category: CategoryEnum = Field(..., description="Business category")
    location: str = Field(..., min_length=2, description="City or location name")
    time_horizon_years: int = Field(..., ge=1, le=30, description="Time horizon in years")
    revenue: Optional[float] = Field(None, ge=0, description="Expected annual revenue")
    cost: Optional[float] = Field(None, ge=0, description="Expected annual cost")
    risk_level: Optional[RiskLevel] = Field(None, description="Risk tolerance")
    land_available: Optional[bool] = Field(None, description="Land availability")
    business_size: Optional[BusinessSize] = Field(None, description="Business size")
    state: Optional[str] = Field(None, description="State name")


class GuidedFormInput(BaseModel):
    budget: float = Field(..., gt=0)
    category: CategoryEnum
    location: str = Field(..., min_length=2)
    time_horizon_years: int = Field(..., ge=1, le=30)
    revenue: Optional[float] = Field(None, ge=0)
    cost: Optional[float] = Field(None, ge=0)
    risk_level: Optional[RiskLevel] = None
    land_available: Optional[bool] = None
    business_size: Optional[BusinessSize] = None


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
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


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
    normalized_input: NormalizedInput
    missing_parameters: List[str]
    confidence: float
