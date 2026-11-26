from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base, SessionLocal
import app.models # Ensure all models are registered with Base
from app.services.seed_data import seed_demo_data
from app.routers import (
    auth_router,
    loans_router,
    analysis_router,
    negotiation_router,
    repayments_router,
    dashboard_router
)

# Initialize database schema safely without dropping existing tables
Base.metadata.create_all(bind=engine)

# Auto-seed demo account & realistic initial data for immediate exploration
try:
    with SessionLocal() as db:
        seed_demo_data(db)
except Exception as e:
    import logging
    logging.getLogger(__name__).warning(f"Could not seed demo data on startup: {e}")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Backend API service for AI Powered Debt Relief & Financial Recovery Platform.",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Routers
app.include_router(auth_router, prefix=settings.API_PREFIX)
app.include_router(loans_router, prefix=settings.API_PREFIX)
app.include_router(analysis_router, prefix=settings.API_PREFIX)
app.include_router(negotiation_router, prefix=settings.API_PREFIX)
app.include_router(repayments_router, prefix=settings.API_PREFIX)
app.include_router(dashboard_router, prefix=settings.API_PREFIX)

@app.get("/api/health", tags=["System Health"])
def health_check():
    """Health check endpoint to verify backend status."""
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "gemini_configured": bool(settings.GEMINI_API_KEY)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
