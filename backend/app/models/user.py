from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=True)
    
    # Financial Profile Defaults
    monthly_income = Column(Float, default=0.0, nullable=False)
    essential_expenses = Column(Float, default=0.0, nullable=False)
    current_savings = Column(Float, default=0.0, nullable=False)
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    loans = relationship("Loan", back_populates="user", cascade="all, delete-orphan")
    analyses = relationship("SettlementAnalysis", back_populates="user", cascade="all, delete-orphan")
    negotiation_documents = relationship("NegotiationDocument", back_populates="user", cascade="all, delete-orphan")
    repayments = relationship("RepaymentRecord", back_populates="user", cascade="all, delete-orphan")
