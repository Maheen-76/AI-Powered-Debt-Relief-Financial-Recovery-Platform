from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models.user import User
from app.models.loan import Loan
from app.models.analysis import SettlementAnalysis
from app.schemas.analysis import (
    SettlementInput,
    SettlementAnalysisResponse,
    CalculatedMetrics,
    ScenarioDetail,
    AIGuidance
)
from app.services.financial_calc import run_full_financial_analysis
from app.services.gemini_service import generate_settlement_guidance
from app.utils.security import get_current_user

router = APIRouter(prefix="/analysis", tags=["Settlement Advisor"])

@router.post("/settlement", response_model=SettlementAnalysisResponse, status_code=status.HTTP_201_CREATED)
def run_settlement_analysis(
    req: SettlementInput,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Run full deterministic financial analysis and generate structured settlement recommendations and AI guidance.
    Persists an immutable historical snapshot.
    """
    # If loan_id is specified, verify ownership
    if req.loan_id:
        loan = db.query(Loan).filter(Loan.id == req.loan_id, Loan.user_id == current_user.id).first()
        if not loan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Referenced loan not found or access unauthorized."
            )

    # 1. Deterministic Financial Math
    calc_results = run_full_financial_analysis(req)
    metrics: CalculatedMetrics = calc_results["metrics"]
    scenarios: List[ScenarioDetail] = calc_results["scenarios"]

    # 2. Gemini AI / Fallback Guidance
    guidance: AIGuidance = generate_settlement_guidance(req, metrics, scenarios)

    # 3. Save snapshot to persistent database
    input_snapshot = req.model_dump()
    metrics_snapshot = metrics.model_dump()
    scenarios_snapshot = [s.model_dump() for s in scenarios]
    guidance_snapshot = guidance.model_dump()

    db_analysis = SettlementAnalysis(
        user_id=current_user.id,
        loan_id=req.loan_id,
        input_snapshot=input_snapshot,
        metrics_snapshot=metrics_snapshot,
        scenarios_snapshot=scenarios_snapshot,
        ai_guidance=guidance_snapshot,
        stress_level=metrics.stress_level
    )
    db.add(db_analysis)
    db.commit()
    db.refresh(db_analysis)

    return SettlementAnalysisResponse(
        id=db_analysis.id,
        loan_id=db_analysis.loan_id,
        input_snapshot=db_analysis.input_snapshot,
        metrics=metrics,
        scenarios=scenarios,
        guidance=guidance,
        created_at=db_analysis.created_at
    )

@router.get("/history", response_model=List[SettlementAnalysisResponse])
def get_analysis_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve all past settlement analyses for the authenticated user."""
    analyses = (
        db.query(SettlementAnalysis)
        .filter(SettlementAnalysis.user_id == current_user.id)
        .order_by(desc(SettlementAnalysis.created_at))
        .all()
    )

    results = []
    for a in analyses:
        metrics = CalculatedMetrics(**a.metrics_snapshot)
        scenarios = [ScenarioDetail(**s) for s in a.scenarios_snapshot]
        guidance = AIGuidance(**a.ai_guidance)
        results.append(
            SettlementAnalysisResponse(
                id=a.id,
                loan_id=a.loan_id,
                input_snapshot=a.input_snapshot,
                metrics=metrics,
                scenarios=scenarios,
                guidance=guidance,
                created_at=a.created_at
            )
        )
    return results

@router.get("/{analysis_id}", response_model=SettlementAnalysisResponse)
def get_analysis_detail(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve specific saved settlement analysis snapshot."""
    a = (
        db.query(SettlementAnalysis)
        .filter(SettlementAnalysis.id == analysis_id, SettlementAnalysis.user_id == current_user.id)
        .first()
    )
    if not a:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis record not found.")

    metrics = CalculatedMetrics(**a.metrics_snapshot)
    scenarios = [ScenarioDetail(**s) for s in a.scenarios_snapshot]
    guidance = AIGuidance(**a.ai_guidance)

    return SettlementAnalysisResponse(
        id=a.id,
        loan_id=a.loan_id,
        input_snapshot=a.input_snapshot,
        metrics=metrics,
        scenarios=scenarios,
        guidance=guidance,
        created_at=a.created_at
    )

@router.delete("/{analysis_id}")
def delete_analysis(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a saved settlement analysis from history."""
    a = (
        db.query(SettlementAnalysis)
        .filter(SettlementAnalysis.id == analysis_id, SettlementAnalysis.user_id == current_user.id)
        .first()
    )
    if not a:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis record not found.")

    db.delete(a)
    db.commit()
    return {"message": "Analysis record deleted successfully.", "id": analysis_id}
