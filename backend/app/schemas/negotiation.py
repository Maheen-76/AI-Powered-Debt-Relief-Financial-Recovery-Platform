from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, ConfigDict

class NegotiationGenerateRequest(BaseModel):
    loan_id: Optional[int] = None
    lender_name: str = Field(..., min_length=2)
    loan_type: str = Field(..., min_length=2)
    account_reference: str = Field(..., min_length=2)
    outstanding_balance: float = Field(..., ge=0)
    overdue_days: int = Field(default=0, ge=0)
    monthly_income: float = Field(..., ge=0)
    essential_expenses: float = Field(..., ge=0)
    affordable_monthly_payment: float = Field(default=0.0, ge=0)
    proposed_lump_sum: Optional[float] = Field(default=None, ge=0)
    document_type: str = Field(..., description="One of 8 supported document types")
    tone: str = Field(default="Formal", description="Formal, Polite, Concise, Empathetic")
    hardship_reason: str = Field(..., min_length=5, description="Factual basis for financial difficulty")
    additional_context: Optional[str] = None

class DocumentVersionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    version_number: int
    subject: str
    content: str
    change_summary: Optional[str] = None
    created_at: Optional[datetime] = None

class NegotiationDocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    loan_id: Optional[int] = None
    document_type: str
    tone: str
    subject: str
    content: str
    version: int
    input_snapshot: Dict[str, Any]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    versions: Optional[List[DocumentVersionResponse]] = []

class NegotiationDocumentUpdate(BaseModel):
    subject: str = Field(..., min_length=3)
    content: str = Field(..., min_length=10)
    change_summary: Optional[str] = "Manual borrower revision"
