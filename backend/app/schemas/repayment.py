from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class RepaymentCreate(BaseModel):
    loan_id: int
    payment_type: str = Field(..., description="Regular EMI, Settlement Lump Sum, Partial Hardship Settlement, Other")
    amount_paid: float = Field(..., gt=0)
    payment_date: str = Field(..., description="YYYY-MM-DD or readable date")
    reference_number: Optional[str] = None
    notes: Optional[str] = None

class RepaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    loan_id: int
    lender_name: Optional[str] = None
    loan_type: Optional[str] = None
    payment_type: str
    amount_paid: float
    payment_date: str
    reference_number: Optional[str] = None
    notes: Optional[str] = None
    remaining_balance_after: float
    created_at: Optional[datetime] = None
