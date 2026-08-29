"""
Recommendation Engine
Combines scores from financial, geo, and scheme engines to produce final recommendation
"""

from models.schemas import (
    Recommendation,
    RecommendationCategory,
    Explanation,
    FinancialMetrics,
    GeoAnalysis,
    SchemeAnalysis
)


class RecommendationEngine:
    """Generate recommendations with explainability"""

    # Weights for overall score
    FINANCIAL_WEIGHT = 0.40
    GEO_WEIGHT = 0.25
    SCHEME_WEIGHT = 0.35

    def generate_recommendation(
        self,
        financial: FinancialMetrics,
        geo: GeoAnalysis,
        schemes: SchemeAnalysis
    ) -> Recommendation:
        """
        Generate final recommendation with explanation

        Overall Score = 40% Financial + 25% Geo + 35% Scheme
        """
        # Calculate overall score
        overall_score = (
            financial.financial_score * self.FINANCIAL_WEIGHT +
            geo.geo_score * self.GEO_WEIGHT +
            schemes.scheme_score * self.SCHEME_WEIGHT
        )

        # Determine category
        category = self._get_category(overall_score)

        # Calculate confidence (based on data completeness and score consistency)
        confidence = self._calculate_confidence(financial, geo, schemes, overall_score)

        # Generate explanation
        explanation = self._generate_explanation(financial, geo, schemes, overall_score, category)

        return Recommendation(
            overall_score=round(overall_score, 2),
            category=category,
            confidence_score=round(confidence, 2),
            explanation=explanation,
            financial_weight=self.FINANCIAL_WEIGHT,
            geo_weight=self.GEO_WEIGHT,
            scheme_weight=self.SCHEME_WEIGHT
        )

    def _get_category(self, score: float) -> RecommendationCategory:
        """Map score to recommendation category"""
        if score >= 90:
            return RecommendationCategory.HIGHLY_SUITABLE
        elif score >= 75:
            return RecommendationCategory.SUITABLE
        elif score >= 60:
            return RecommendationCategory.NEEDS_EVALUATION
        else:
            return RecommendationCategory.NOT_RECOMMENDED

    def _calculate_confidence(
        self,
        financial: FinancialMetrics,
        geo: GeoAnalysis,
        schemes: SchemeAnalysis,
        overall_score: float
    ) -> float:
        """
        Calculate confidence score based on:
        - Score consistency across dimensions
        - Number of schemes matched
        - Data completeness
        """
        # Score variance (lower variance = higher confidence)
        scores = [financial.financial_score, geo.geo_score, schemes.scheme_score]
        avg_score = sum(scores) / len(scores)
        variance = sum((s - avg_score) ** 2 for s in scores) / len(scores)
        consistency_score = max(0, 100 - variance)

        # Scheme availability (more schemes = higher confidence)
        scheme_confidence = min(100, (schemes.total_schemes_matched / 10) * 100)

        # Overall score strength
        score_strength = overall_score

        # Weighted confidence
        confidence = (
            consistency_score * 0.40 +
            scheme_confidence * 0.30 +
            score_strength * 0.30
        )

        return max(0, min(100, confidence))

    def _generate_explanation(
        self,
        financial: FinancialMetrics,
        geo: GeoAnalysis,
        schemes: SchemeAnalysis,
        overall_score: float,
        category: RecommendationCategory
    ) -> Explanation:
        """Generate deterministic, evidence-based explanation"""
        reasons = []
        strengths = []
        weaknesses = []
        next_steps = []

        # Financial analysis
        if financial.roi_percentage > 100:
            reasons.append(f"Strong ROI projection of {financial.roi_percentage:.1f}% over {financial.payback_years:.1f} years")
            strengths.append(f"High return potential with ₹{financial.annual_profit:,.0f} annual profit")
        elif financial.roi_percentage > 50:
            reasons.append(f"Moderate ROI of {financial.roi_percentage:.1f}% expected")
        else:
            reasons.append(f"Conservative ROI of {financial.roi_percentage:.1f}%")
            weaknesses.append("Lower profit margins may require cost optimization")

        if financial.payback_years <= 3:
            strengths.append(f"Quick payback period of {financial.payback_years:.1f} years")
        elif financial.payback_years > 5:
            weaknesses.append(f"Extended payback period of {financial.payback_years:.1f} years")

        # Geo analysis
        reasons.append(f"Location has {geo.accessibility_rating.lower()} infrastructure accessibility")
        if geo.geo_score >= 70:
            strengths.append(f"Excellent support infrastructure with {len(geo.nearby_facilities)} nearby facilities")
        elif geo.geo_score < 50:
            weaknesses.append("Limited infrastructure may increase operational challenges")

        # Scheme analysis
        if schemes.total_schemes_matched >= 5:
            reasons.append(f"{schemes.total_schemes_matched} eligible government schemes identified")
            strengths.append("Strong government support available through multiple schemes")
        elif schemes.total_schemes_matched > 0:
            reasons.append(f"{schemes.total_schemes_matched} government scheme(s) available")
        else:
            weaknesses.append("Limited government scheme support identified")

        # Category-specific guidance
        if category == RecommendationCategory.HIGHLY_SUITABLE:
            next_steps.extend([
                "Review top 3 matched government schemes for subsidy applications",
                "Develop detailed business plan with financial projections",
                "Secure necessary permits and registrations",
                "Begin site preparation and supplier identification"
            ])
        elif category == RecommendationCategory.SUITABLE:
            next_steps.extend([
                "Conduct market research to validate demand assumptions",
                "Apply for identified government schemes to reduce capital requirements",
                "Explore partnership opportunities to share risk",
                "Develop phased implementation approach"
            ])
        elif category == RecommendationCategory.NEEDS_EVALUATION:
            next_steps.extend([
                "Conduct detailed feasibility study addressing identified weaknesses",
                "Explore alternative locations with better infrastructure",
                "Revise business model to improve financial viability",
                "Consult with industry experts and successful entrepreneurs"
            ])
        else:
            next_steps.extend([
                "Reconsider business category or scale of operations",
                "Explore alternative locations with stronger support infrastructure",
                "Increase initial capital to improve viability",
                "Seek mentorship before proceeding with investment"
            ])

        return Explanation(
            reasons=reasons,
            strengths=strengths if strengths else ["Baseline viability established"],
            weaknesses=weaknesses if weaknesses else ["No major concerns identified"],
            next_steps=next_steps
        )


# Global instance
recommendation_engine = RecommendationEngine()
