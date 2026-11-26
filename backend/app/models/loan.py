from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base

class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    lender_name = Column(String(255), nullable=False)
    loan_type = Column(String(100), nullable=False) # Personal, Credit Card, Home Loan, Auto Loan, Education, Medical, Business, Other
    account_reference = Column(String(100), nullable=False)
    original_amount = Column(Float, nullable=False, default=0.0)
    outstanding_balance = Column(Float, nullable=False, default=0.0)
    monthly_emi = Column(Float, nullable=False, default=0.0)
    interest_rate = Column(Float, default=0.0) # in %
    overdue_days = Column(Integer, default=0)
    missed_installments_amount = Column(Float, default=0.0)
    start_date = Column(String(50), nullable=True)
    next_due_date = Column(String(50), nullable=True)
    status = Column(String(50), default="Active") # Active, Overdue, Critical Default, In Negotiation, Settled, Closed
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="loans")
    analyses = relationship("SettlementAnalysis", back_populates="loan")
    negotiation_documents = relationship("NegotiationDocument", back_populates="loan")
    repayments = relationship("RepaymentRecord", back_populates="loan", cascade="all, delete-orphan")

    @property
    def masked_account_reference(self) -> str:
        if not self.account_reference:
            return "••••"
        ref = str(self.account_reference).strip()
        if len(ref) <= 4:
            return "••••" + ref
        return f"••••{ref[-4:]}"
