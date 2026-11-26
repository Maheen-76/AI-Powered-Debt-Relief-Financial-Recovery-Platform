from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class LoanBase(BaseModel):
    lender_name: str = Field(..., min_length=2, max_length=255)
    loan_type: str = Field(..., description="Personal, Credit Card, Home Loan, Auto Loan, Education, Medical, Business, Other")
    account_reference: str = Field(..., min_length=2, max_length=100)
    original_amount: float = Field(..., ge=0)
    outstanding_balance: float = Field(..., ge=0)
    monthly_emi: float = Field(default=0.0, ge=0)
    interest_rate: Optional[float] = Field(default=0.0, ge=0)
    overdue_days: Optional[int] = Field(default=0, ge=0)
    missed_installments_amount: Optional[float] = Field(default=0.0, ge=0)
    start_date: Optional[str] = None
    next_due_date: Optional[str] = None
    status: Optional[str] = Field(default="Active", description="Active, Overdue, Critical Default, In Negotiation, Settled, Closed")
    notes: Optional[str] = None

class LoanCreate(LoanBase):
    pass

class LoanUpdate(BaseModel):
    lender_name: Optional[str] = None
    loan_type: Optional[str] = None
    account_reference: Optional[str] = None
    original_amount: Optional[float] = Field(default=None, ge=0)
    outstanding_balance: Optional[float] = Field(default=None, ge=0)
    monthly_emi: Optional[float] = Field(default=None, ge=0)
    interest_rate: Optional[float] = Field(default=None, ge=0)
    overdue_days: Optional[int] = Field(default=None, ge=0)
    missed_installments_amount: Optional[float] = Field(default=None, ge=0)
    start_date: Optional[str] = None
    next_due_date: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class LoanResponse(LoanBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    masked_account_reference: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class LoanSummaryStats(BaseModel):
    total_outstanding: float
    total_monthly_emi: float
    total_loans: int
    active_loans_count: int
    overdue_loans_count: int
    critical_loans_count: int
    settled_loans_count: int
