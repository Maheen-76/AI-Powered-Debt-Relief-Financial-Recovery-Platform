from typing import List, Dict, Any, Optional
from pydantic import BaseModel

class DashboardSummary(BaseModel):
    total_debt: float
    total_monthly_emi: float
    monthly_income: float
    essential_expenses: float
    monthly_surplus: float
    emi_to_income_ratio: float
    debt_to_income_ratio: float
    active_loans_count: int
    overdue_loans_count: int
    critical_loans_count: int
    settled_loans_count: int
    stress_level: str
    stress_score: int
    total_saved_negotiations: int
    total_analyses_run: int
    total_settlement_savings_recorded: float

class LenderDistribution(BaseModel):
    name: str
    amount: float
    percentage: float
    color: Optional[str] = None

class EMIDistribution(BaseModel):
    name: str
    emi: float
    percentage: float

class IncomeVsObligations(BaseModel):
    income: float
    essential_expenses: float
    monthly_emi: float
    monthly_surplus: float

class DashboardCharts(BaseModel):
    debt_by_lender: List[LenderDistribution]
    emi_distribution: List[EMIDistribution]
    income_vs_obligations: IncomeVsObligations
    recovery_timeline: List[Dict[str, Any]]
