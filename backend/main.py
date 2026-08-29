"""
SIH26092 - Architecture-Driven Decision Support Platform
Main FastAPI Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router as api_router

app = FastAPI(
    title="SIH26092 Decision Support Platform",
    description="AI-powered decision support with financial, geospatial, and scheme intelligence",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",

        # Vercel deployments
        "https://sih-demo-proposal.vercel.app",
        "https://sih-demo-proposal-bemsygeal-shaurya-ltm.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# ROUTES
# ==========================================

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "service": "SIH26092 Decision Support Platform",
        "version": "1.0.0",
        "status": "operational",
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "services": {
            "normalization": "operational",
            "financial_engine": "operational",
            "geo_engine": "operational",
            "scheme_engine": "operational",
            "recommendation_engine": "operational",
        },
    }


if __name__ == "__main__":
    import os
    import uvicorn

    port = int(os.getenv("PORT", 8000))

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=False,
    )
