"""
FastAPI Routes
"""

from fastapi import APIRouter, HTTPException
from models.schemas import (
    PromptParseRequest,
    PromptParseResponse,
    GuidedFormInput,
    NormalizedInput,
    FullAnalysisResponse
)
from services.normalization import normalization_service
from services.financial_engine import financial_engine
from services.geo_engine import geo_engine
from services.scheme_engine import scheme_engine
from services.recommendation_engine import recommendation_engine

router = APIRouter()


@router.post("/parse-prompt", response_model=PromptParseResponse)
async def parse_prompt(request: PromptParseRequest):
    """
    Parse natural language prompt and extract structured parameters
    """
    try:
        normalized, missing, confidence = normalization_service.normalize_from_prompt(request.prompt)

        return PromptParseResponse(
            normalized_input=normalized if normalized else None,
            missing_parameters=missing,
            confidence=confidence
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze", response_model=FullAnalysisResponse)
async def analyze(normalized_input: NormalizedInput):
    """
    Complete analysis pipeline:
    1. Financial analysis
    2. Geospatial analysis
    3. Scheme matching
    4. Recommendation generation
    """
    try:
        # Run all analyses
        financial_analysis = financial_engine.calculate_metrics(normalized_input)
        geo_analysis = geo_engine.analyze_location(normalized_input)
        scheme_analysis = scheme_engine.analyze_schemes(normalized_input)

        # Generate recommendation
        recommendation = recommendation_engine.generate_recommendation(
            financial=financial_analysis,
            geo=geo_analysis,
            schemes=scheme_analysis
        )

        return FullAnalysisResponse(
            normalized_input=normalized_input,
            financial_analysis=financial_analysis,
            geo_analysis=geo_analysis,
            scheme_analysis=scheme_analysis,
            recommendation=recommendation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/financial/analyze")
async def analyze_financial(normalized_input: NormalizedInput):
    """Financial analysis only"""
    try:
        return financial_engine.calculate_metrics(normalized_input)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/geospatial/analyze")
async def analyze_geospatial(normalized_input: NormalizedInput):
    """Geospatial analysis only"""
    try:
        return geo_engine.analyze_location(normalized_input)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/schemes/match")
async def match_schemes(normalized_input: NormalizedInput):
    """Scheme matching only"""
    try:
        return scheme_engine.analyze_schemes(normalized_input)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recommendation/generate")
async def generate_recommendation(normalized_input: NormalizedInput):
    """Generate recommendation from all analyses"""
    try:
        financial_analysis = financial_engine.calculate_metrics(normalized_input)
        geo_analysis = geo_engine.analyze_location(normalized_input)
        scheme_analysis = scheme_engine.analyze_schemes(normalized_input)

        return recommendation_engine.generate_recommendation(
            financial=financial_analysis,
            geo=geo_analysis,
            schemes=scheme_analysis
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
