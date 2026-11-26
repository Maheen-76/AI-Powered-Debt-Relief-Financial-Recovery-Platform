from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, ConfigDict

class SettlementInput(BaseModel):
    loan_id: Optional[int] = None
    lender_name: Optional[str] = "Selected Lender"
    loan_type: Optional[str] = "Unsecured Debt"
    account_reference: Optional[str] = None
    current_outstanding: float = Field(..., ge=0, description="Total outstanding debt amount")
    monthly_income: float = Field(..., ge=0, description="Gross monthly verifiable income")
    essential_expenses: float = Field(..., ge=0, description="Rent, food, medical, utilities")
    total_monthly_emi: float = Field(default=0.0, ge=0, description="All ongoing loan EMIs")
    other_debt_payments: float = Field(default=0.0, ge=0, description="Credit card minimums, informal debt")
    current_savings: float = Field(default=0.0, ge=0, description="Liquid savings/cash reserves")
    overdue_days: int = Field(default=0, ge=0, description="Number of days payments have been overdue")
    proposed_repayment_capacity: float = Field(default=0.0, ge=0, description="Amount borrower believes they can spare monthly")
    expected_income_changes: Optional[str] = None
    borrower_hardship_reason: Optional[str] = None

class ScenarioDetail(BaseModel):
    id: str # conservative, balanced, restructure
    name: str
    target_lender_profile: str
    offer_amount: float
    offer_percentage: float
    potential_reduction: float
    repayment_structure: str
    installment_months: int
    installment_amount: Optional[float] = None
    feasibility_rating: str # High, Moderate, Stretched
    pros: List[str]
    cons: List[str]
    credit_score_impact: str
    recommended_context: str

class CalculatedMetrics(BaseModel):
    monthly_surplus: float
    emi_to_income_ratio: float
    debt_to_income_ratio: float
    affordable_settlement_min: float
    affordable_settlement_max: float
    recommended_emergency_buffer: float
    effective_available_savings: float
    settlement_percentage: float
    potential_reduction: float
    stress_level: str # Low, Moderate, High, Critical
    stress_score: int # 0 to 100
    stress_factors: List[str]

class AIGuidance(BaseModel):
    executive_summary: str
    personalized_strategy: List[str]
    lender_talking_points: List[str]
    recommended_action_plan: List[str]
    questions_to_ask_lender: List[str]
    is_ai_generated: bool
    ai_disclaimer: str

class SettlementAnalysisResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
    loan_id: Optional[int] = None
    input_snapshot: Dict[str, Any]
    metrics: CalculatedMetrics
    scenarios: List[ScenarioDetail]
    guidance: AIGuidance
    created_at: Optional[datetime] = None
