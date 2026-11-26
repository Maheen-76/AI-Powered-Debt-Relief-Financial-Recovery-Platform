from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.loan import Loan
from app.models.analysis import SettlementAnalysis
from app.models.negotiation import NegotiationDocument
from app.models.repayment import RepaymentRecord
from app.schemas.dashboard import (
    DashboardSummary,
    DashboardCharts,
    LenderDistribution,
    EMIDistribution,
    IncomeVsObligations
)
from app.services.financial_calc import (
    calculate_monthly_surplus,
    calculate_emi_to_income_ratio,
    calculate_debt_to_income_ratio,
    calculate_financial_stress
)
from app.utils.security import get_current_user

router = APIRouter(prefix="/dashboard", tags=["Dashboard Analytics"])

LENDER_PALETTE = ["#0d9488", "#0284c7", "#f59e0b", "#ef4444", "#8b5cf6", "#ec4899", "#10b981", "#64748b"]

@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve comprehensive financial summary metrics calculated from real user records."""
    loans = db.query(Loan).filter(Loan.user_id == current_user.id).all()
    
    # Debt metrics (exclude Settled/Closed)
    active_loans = [l for l in loans if l.status not in ["Settled", "Closed"]]
    total_debt = sum(l.outstanding_balance for l in active_loans)
    total_monthly_emi = sum(l.monthly_emi for l in active_loans)
    
    active_count = len(active_loans)
    overdue_count = sum(1 for l in active_loans if l.overdue_days > 0 or l.status == "Overdue")
    critical_count = sum(1 for l in active_loans if l.overdue_days >= 90)
    settled_count = sum(1 for l in loans if l.status in ["Settled", "Closed"])

    # User financial profile figures
    income = current_user.monthly_income or 0.0
    expenses = current_user.essential_expenses or 0.0
    savings = current_user.current_savings or 0.0

    # Deterministic calculations
    surplus = calculate_monthly_surplus(income, expenses, total_monthly_emi)
    emi_ratio = calculate_emi_to_income_ratio(total_monthly_emi, income)
    dti_ratio = calculate_debt_to_income_ratio(total_monthly_emi, 0.0, income)

    max_overdue = max((l.overdue_days for l in active_loans), default=0)
    stress_level, stress_score, _ = calculate_financial_stress(
        monthly_income=income,
        essential_expenses=expenses,
        monthly_surplus=surplus,
        emi_to_income=emi_ratio,
        dti=dti_ratio,
        overdue_days=max_overdue,
        current_savings=savings
    )

    # Activity counts
    analyses_count = db.query(SettlementAnalysis).filter(SettlementAnalysis.user_id == current_user.id).count()
    letters_count = db.query(NegotiationDocument).filter(NegotiationDocument.user_id == current_user.id).count()

    # Track recorded settlement savings
    # (difference between original balance and actual amount paid for settled loans)
    settled_loans = [l for l in loans if l.status in ["Settled", "Closed"]]
    repayments = db.query(RepaymentRecord).filter(RepaymentRecord.user_id == current_user.id).all()
    settled_loan_ids = {l.id for l in settled_loans}
    
    total_savings_recorded = 0.0
    for s_loan in settled_loans:
        paid_for_loan = sum(r.amount_paid for r in repayments if r.loan_id == s_loan.id)
        if s_loan.original_amount > paid_for_loan:
            total_savings_recorded += (s_loan.original_amount - paid_for_loan)

    return DashboardSummary(
        total_debt=round(total_debt, 2),
        total_monthly_emi=round(total_monthly_emi, 2),
        monthly_income=round(income, 2),
        essential_expenses=round(expenses, 2),
        monthly_surplus=round(surplus, 2),
        emi_to_income_ratio=round(emi_ratio, 2),
        debt_to_income_ratio=round(dti_ratio, 2),
        active_loans_count=active_count,
        overdue_loans_count=overdue_count,
        critical_loans_count=critical_count,
        settled_loans_count=settled_count,
        stress_level=stress_level,
        stress_score=stress_score,
        total_saved_negotiations=letters_count,
        total_analyses_run=analyses_count,
        total_settlement_savings_recorded=round(total_savings_recorded, 2)
    )

@router.get("/charts", response_model=DashboardCharts)
def get_dashboard_charts(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve chart-ready datasets formatted for Recharts."""
    loans = db.query(Loan).filter(Loan.user_id == current_user.id).all()
    active_loans = [l for l in loans if l.status not in ["Settled", "Closed"]]
    
    total_debt = sum(l.outstanding_balance for l in active_loans)
    total_emi = sum(l.monthly_emi for l in active_loans)

    # 1. Debt by Lender
    debt_by_lender: List[LenderDistribution] = []
    for i, l in enumerate(active_loans):
        pct = (l.outstanding_balance / total_debt * 100.0) if total_debt > 0 else 0.0
        color = LENDER_PALETTE[i % len(LENDER_PALETTE)]
        debt_by_lender.append(
            LenderDistribution(
                name=f"{l.lender_name} ({l.loan_type})",
                amount=round(l.outstanding_balance, 2),
                percentage=round(pct, 1),
                color=color
            )
        )

    # 2. EMI Distribution
    emi_distribution: List[EMIDistribution] = []
    for l in active_loans:
        pct = (l.monthly_emi / total_emi * 100.0) if total_emi > 0 else 0.0
        emi_distribution.append(
            EMIDistribution(
                name=f"{l.lender_name}",
                emi=round(l.monthly_emi, 2),
                percentage=round(pct, 1)
            )
        )

    # 3. Income vs Obligations
    income = current_user.monthly_income or 0.0
    expenses = current_user.essential_expenses or 0.0
    surplus = calculate_monthly_surplus(income, expenses, total_emi)

    income_vs_obligations = IncomeVsObligations(
        income=round(income, 2),
        essential_expenses=round(expenses, 2),
        monthly_emi=round(total_emi, 2),
        monthly_surplus=round(surplus, 2)
    )

    # 4. Recovery / Repayment Timeline
    repayments = (
        db.query(RepaymentRecord)
        .filter(RepaymentRecord.user_id == current_user.id)
        .order_by(RepaymentRecord.payment_date.asc())
        .all()
    )
    timeline = []
    for r in repayments:
        timeline.append({
            "date": r.payment_date,
            "amount": r.amount_paid,
            "type": r.payment_type,
            "remaining": r.remaining_balance_after
        })

    return DashboardCharts(
        debt_by_lender=debt_by_lender,
        emi_distribution=emi_distribution,
        income_vs_obligations=income_vs_obligations,
        recovery_timeline=timeline
    )
