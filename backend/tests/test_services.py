"""
PyTest Suite for the backend services
"""

import sys
import os

# Add backend directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.schemas import NormalizedInput, CategoryEnum
from services.prompt_parser.parser import prompt_parser
from services.financial_engine.calculator import financial_engine
from services.geo_engine.calculator import geo_engine
from services.scheme_engine.matcher import scheme_engine
from services.recommendation_engine.generator import recommendation_engine


def test_prompt_parser():
    prompt = "I have ₹5 lakh and want to start a dairy business near Pune."
    normalized, missing, confidence = prompt_parser.parse(prompt)

    assert normalized is not None
    assert normalized.budget == 500000.0
    assert normalized.category == CategoryEnum.DAIRY
    assert normalized.location == "Pune"
    assert normalized.state == "Maharashtra"
    assert len(missing) == 0
    assert confidence == 1.0
    print("[PASS] Prompt parser test passed")


def test_financial_engine():
    input_data = NormalizedInput(
        budget=500000.0,
        category=CategoryEnum.DAIRY,
        location="Pune",
        time_horizon_years=5,
        state="Maharashtra"
    )

    metrics = financial_engine.calculate_metrics(input_data)
    assert metrics.investment == 500000.0
    assert metrics.annual_revenue > 0
    assert metrics.annual_cost > 0
    assert metrics.annual_profit == metrics.annual_revenue - metrics.annual_cost
    assert metrics.roi_percentage > 0
    assert metrics.payback_years > 0
    assert metrics.financial_score > 0
    print("[PASS] Financial engine test passed")


def test_geo_engine():
    input_data = NormalizedInput(
        budget=500000.0,
        category=CategoryEnum.DAIRY,
        location="Pune",
        time_horizon_years=5,
        state="Maharashtra"
    )

    geo_analysis = geo_engine.analyze_location(input_data)
    assert geo_analysis.location == "Pune"
    assert geo_analysis.state == "Maharashtra"
    assert len(geo_analysis.nearby_facilities) > 0
    assert geo_analysis.geo_score > 0
    print("[PASS] Geo engine test passed")


def test_scheme_engine():
    input_data = NormalizedInput(
        budget=500000.0,
        category=CategoryEnum.DAIRY,
        location="Pune",
        time_horizon_years=5,
        state="Maharashtra"
    )

    scheme_analysis = scheme_engine.analyze_schemes(input_data)
    assert len(scheme_analysis.eligible_schemes) >= 0
    assert scheme_analysis.scheme_score >= 0
    print("[PASS] Scheme engine test passed")


def test_recommendation_engine():
    input_data = NormalizedInput(
        budget=500000.0,
        category=CategoryEnum.DAIRY,
        location="Pune",
        time_horizon_years=5,
        state="Maharashtra"
    )

    financial = financial_engine.calculate_metrics(input_data)
    geo = geo_engine.analyze_location(input_data)
    schemes = scheme_engine.analyze_schemes(input_data)

    rec = recommendation_engine.generate_recommendation(financial, geo, schemes)
    assert rec.overall_score > 0
    assert rec.category is not None
    assert rec.confidence_score > 0
    assert len(rec.explanation.reasons) > 0
    assert len(rec.explanation.next_steps) > 0
    print("[PASS] Recommendation engine test passed")


if __name__ == "__main__":
    print("Running backend tests...")
    test_prompt_parser()
    test_financial_engine()
    test_geo_engine()
    test_scheme_engine()
    test_recommendation_engine()
    print("\n[SUCCESS] All tests passed successfully!")
