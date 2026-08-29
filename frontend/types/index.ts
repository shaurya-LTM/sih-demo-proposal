export type CategoryEnum =
  | "Agriculture"
  | "Manufacturing"
  | "Services"
  | "Dairy"
  | "Food Processing"
  | "Retail"
  | "Logistics";

export type RiskLevel = "Low" | "Medium" | "High";
export type BusinessSize = "Small" | "Medium" | "Large";
export type Gender = "Male" | "Female" | "Other";
export type Caste = "General" | "OBC" | "SC" | "ST" | "EWS";

export interface NormalizedInput {
  // Personal Information
  name: string;
  age: number;
  gender: Gender;
  caste: Caste;

  // Business Information
  budget: number;
  category: CategoryEnum;
  location: string;
  time_horizon_years: number;

  // Optional fields
  revenue?: number;
  cost?: number;
  risk_level?: RiskLevel;
  land_available?: boolean;
  business_size?: BusinessSize;
  state?: string;
  phone?: string;
  email?: string;
  education?: string;
  experience_years?: number;
}

export interface FinancialMetrics {
  investment: number;
  annual_revenue: number;
  annual_cost: number;
  annual_profit: number;
  total_profit: number;
  roi_percentage: number;
  payback_years: number;
  financial_score: number;
}

export interface Coordinates {
  latitude: number;
  longitude: number;
}

export interface Facility {
  name: string;
  type: string;
  distance_km: number;
  coordinates: Coordinates;
}

export interface GeoAnalysis {
  location: string;
  state: string;
  coordinates: Coordinates;
  nearby_facilities: Facility[];
  geo_score: number;
  accessibility_rating: string;
}

export interface Scheme {
  id: string;
  name: string;
  category: string;
  state: string;
  description: string;
  benefits: string;
  investment_min: number;
  investment_max: number;
  match_score: number;
  eligibility_met: boolean;
}

export interface SchemeAnalysis {
  eligible_schemes: Scheme[];
  scheme_score: number;
  total_schemes_matched: number;
}

export type RecommendationCategory =
  | "Highly Suitable"
  | "Suitable"
  | "Needs Evaluation"
  | "Not Recommended";

export interface Explanation {
  reasons: string[];
  strengths: string[];
  weaknesses: string[];
  next_steps: string[];
}

export interface Recommendation {
  overall_score: number;
  category: RecommendationCategory;
  confidence_score: number;
  explanation: Explanation;
  financial_weight: number;
  geo_weight: number;
  scheme_weight: number;
}

export interface FullAnalysisResponse {
  normalized_input: NormalizedInput;
  financial_analysis: FinancialMetrics;
  geo_analysis: GeoAnalysis;
  scheme_analysis: SchemeAnalysis;
  recommendation: Recommendation;
}

export interface PromptParseResponse {
  normalized_input: NormalizedInput | null;
  missing_parameters: string[];
  confidence: number;
}
