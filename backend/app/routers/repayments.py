from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models.user import User
from app.models.loan import Loan
from app.models.repayment import RepaymentRecord
from app.schemas.repayment import RepaymentCreate, RepaymentResponse
from app.utils.security import get_current_user

router = APIRouter(prefix="/repayments", tags=["Repayment & Settlement Tracking"])

@router.post("", response_model=RepaymentResponse, status_code=status.HTTP_201_CREATED)
def record_repayment(
    req: RepaymentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Record an actual loan repayment or settlement payment.
    Updates the loan's outstanding balance and status in a single transaction.
    """
    loan = db.query(Loan).filter(Loan.id == req.loan_id, Loan.user_id == current_user.id).first()
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan record not found or access unauthorized."
        )

    # Compute new balance
    remaining_balance = max(0.0, round(loan.outstanding_balance - req.amount_paid, 2))
    loan.outstanding_balance = remaining_balance

    if remaining_balance == 0 or "settlement" in req.payment_type.lower():
        loan.status = "Settled"
        loan.monthly_emi = 0.0
        loan.overdue_days = 0

    repayment = RepaymentRecord(
        user_id=current_user.id,
        loan_id=loan.id,
        payment_type=req.payment_type,
        amount_paid=req.amount_paid,
        payment_date=req.payment_date,
        reference_number=req.reference_number,
        notes=req.notes,
        remaining_balance_after=remaining_balance
    )
    db.add(repayment)
    db.commit()
    db.refresh(repayment)

    return RepaymentResponse(
        id=repayment.id,
        loan_id=repayment.loan_id,
        lender_name=loan.lender_name,
        loan_type=loan.loan_type,
        payment_type=repayment.payment_type,
        amount_paid=repayment.amount_paid,
        payment_date=repayment.payment_date,
        reference_number=repayment.reference_number,
        notes=repayment.notes,
        remaining_balance_after=repayment.remaining_balance_after,
        created_at=repayment.created_at
    )

@router.get("", response_model=List[RepaymentResponse])
def get_repayment_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve all recorded repayments and settlement transactions for the user."""
    records = (
        db.query(RepaymentRecord)
        .filter(RepaymentRecord.user_id == current_user.id)
        .order_by(desc(RepaymentRecord.created_at))
        .all()
    )

    results = []
    for r in records:
        loan = db.query(Loan).filter(Loan.id == r.loan_id).first()
        results.append(
            RepaymentResponse(
                id=r.id,
                loan_id=r.loan_id,
                lender_name=loan.lender_name if loan else "Unknown Lender",
                loan_type=loan.loan_type if loan else "General Debt",
                payment_type=r.payment_type,
                amount_paid=r.amount_paid,
                payment_date=r.payment_date,
                reference_number=r.reference_number,
                notes=r.notes,
                remaining_balance_after=r.remaining_balance_after,
                created_at=r.created_at
            )
        )
    return results

@router.delete("/{repayment_id}")
def delete_repayment(
    repayment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a recorded repayment entry."""
    r = db.query(RepaymentRecord).filter(RepaymentRecord.id == repayment_id, RepaymentRecord.user_id == current_user.id).first()
    if not r:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Repayment record not found.")

    db.delete(r)
    db.commit()
    return {"message": "Repayment record deleted successfully.", "id": repayment_id}
