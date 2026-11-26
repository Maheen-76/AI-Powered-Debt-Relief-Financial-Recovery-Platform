from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models.user import User
from app.models.loan import Loan
from app.models.negotiation import NegotiationDocument, DocumentVersion
from app.schemas.negotiation import (
    NegotiationGenerateRequest,
    NegotiationDocumentResponse,
    NegotiationDocumentUpdate,
    DocumentVersionResponse
)
from app.services.gemini_service import generate_negotiation_letter_ai
from app.utils.security import get_current_user

router = APIRouter(prefix="/negotiation", tags=["Negotiation Letters"])

@router.post("/generate", response_model=NegotiationDocumentResponse, status_code=status.HTTP_201_CREATED)
def generate_negotiation_letter(
    req: NegotiationGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Generate an intelligent lender negotiation letter draft using Gemini AI (with fallback).
    Persists document and initial version snapshot.
    """
    if req.loan_id:
        loan = db.query(Loan).filter(Loan.id == req.loan_id, Loan.user_id == current_user.id).first()
        if not loan:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Referenced loan not found.")

    subject, content, is_ai = generate_negotiation_letter_ai(req)

    doc = NegotiationDocument(
        user_id=current_user.id,
        loan_id=req.loan_id,
        document_type=req.document_type,
        tone=req.tone,
        subject=subject,
        content=content,
        input_snapshot=req.model_dump(),
        version=1
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    # Save initial version
    initial_ver = DocumentVersion(
        document_id=doc.id,
        version_number=1,
        subject=subject,
        content=content,
        change_summary="Initial AI generation" if is_ai else "Initial deterministic draft generation"
    )
    db.add(initial_ver)
    db.commit()
    db.refresh(doc)

    return doc

@router.get("/history", response_model=List[NegotiationDocumentResponse])
def get_negotiation_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve all negotiation documents for the authenticated user."""
    docs = (
        db.query(NegotiationDocument)
        .filter(NegotiationDocument.user_id == current_user.id)
        .order_by(desc(NegotiationDocument.updated_at))
        .all()
    )
    return docs

@router.get("/{document_id}", response_model=NegotiationDocumentResponse)
def get_negotiation_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve a specific negotiation document with its version history."""
    doc = (
        db.query(NegotiationDocument)
        .filter(NegotiationDocument.id == document_id, NegotiationDocument.user_id == current_user.id)
        .first()
    )
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Negotiation document not found.")
    return doc

@router.put("/{document_id}", response_model=NegotiationDocumentResponse)
def update_negotiation_document(
    document_id: int,
    req: NegotiationDocumentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save an edited revision of the document and record a new version entry."""
    doc = (
        db.query(NegotiationDocument)
        .filter(NegotiationDocument.id == document_id, NegotiationDocument.user_id == current_user.id)
        .first()
    )
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Negotiation document not found.")

    new_version_num = doc.version + 1
    doc.version = new_version_num
    doc.subject = req.subject.strip()
    doc.content = req.content.strip()

    # Record version snapshot
    version_entry = DocumentVersion(
        document_id=doc.id,
        version_number=new_version_num,
        subject=doc.subject,
        content=doc.content,
        change_summary=req.change_summary or "Borrower manual edits"
    )
    db.add(version_entry)
    db.commit()
    db.refresh(doc)
    return doc

@router.post("/{document_id}/regenerate", response_model=NegotiationDocumentResponse)
def regenerate_negotiation_document(
    document_id: int,
    tone: str = "Formal",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Regenerate document content using existing input parameters with a new tone."""
    doc = (
        db.query(NegotiationDocument)
        .filter(NegotiationDocument.id == document_id, NegotiationDocument.user_id == current_user.id)
        .first()
    )
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Negotiation document not found.")

    input_data = doc.input_snapshot.copy()
    input_data["tone"] = tone
    gen_req = NegotiationGenerateRequest(**input_data)

    subject, content, is_ai = generate_negotiation_letter_ai(gen_req)

    new_version_num = doc.version + 1
    doc.version = new_version_num
    doc.tone = tone
    doc.subject = subject
    doc.content = content
    doc.input_snapshot = input_data

    version_entry = DocumentVersion(
        document_id=doc.id,
        version_number=new_version_num,
        subject=subject,
        content=content,
        change_summary=f"Regenerated with tone: {tone}"
    )
    db.add(version_entry)
    db.commit()
    db.refresh(doc)
    return doc

@router.delete("/{document_id}")
def delete_negotiation_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a negotiation document and all its versions."""
    doc = (
        db.query(NegotiationDocument)
        .filter(NegotiationDocument.id == document_id, NegotiationDocument.user_id == current_user.id)
        .first()
    )
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Negotiation document not found.")

    db.delete(doc)
    db.commit()
    return {"message": "Negotiation document deleted successfully.", "id": document_id}
