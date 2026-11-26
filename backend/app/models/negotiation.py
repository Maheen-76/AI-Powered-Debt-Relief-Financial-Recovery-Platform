from sqlalchemy import Column, Integer, String, Text, JSON, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base

class NegotiationDocument(Base):
    __tablename__ = "negotiation_documents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    loan_id = Column(Integer, ForeignKey("loans.id", ondelete="SET NULL"), nullable=True, index=True)
    
    document_type = Column(String(150), nullable=False)
    tone = Column(String(50), default="Formal") # Formal, Polite, Concise, Empathetic
    subject = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    
    input_snapshot = Column(JSON, nullable=False)
    version = Column(Integer, default=1)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="negotiation_documents")
    loan = relationship("Loan", back_populates="negotiation_documents")
    versions = relationship("DocumentVersion", back_populates="document", cascade="all, delete-orphan", order_by="desc(DocumentVersion.version_number)")

class DocumentVersion(Base):
    __tablename__ = "document_versions"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("negotiation_documents.id", ondelete="CASCADE"), nullable=False, index=True)
    
    version_number = Column(Integer, nullable=False)
    subject = Column(String(500), nullable=False)
    content = Column(Text, nullable=False)
    change_summary = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship
    document = relationship("NegotiationDocument", back_populates="versions")
