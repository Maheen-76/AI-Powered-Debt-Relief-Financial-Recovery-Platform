from sqlalchemy import Column, Integer, String, JSON, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base

class SettlementAnalysis(Base):
    __tablename__ = "settlement_analyses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    loan_id = Column(Integer, ForeignKey("loans.id", ondelete="SET NULL"), nullable=True, index=True)
    
    # Store complete historical snapshot of user inputs, deterministic metrics, scenarios, and AI guidance
    input_snapshot = Column(JSON, nullable=False)
    metrics_snapshot = Column(JSON, nullable=False)
    scenarios_snapshot = Column(JSON, nullable=False)
    ai_guidance = Column(JSON, nullable=False)
    
    stress_level = Column(String(50), default="Moderate") # Low, Moderate, High, Critical
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    user = relationship("User", back_populates="analyses")
    loan = relationship("Loan", back_populates="analyses")
