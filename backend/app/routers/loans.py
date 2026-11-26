from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc
from app.database import get_db
from app.models.user import User
from app.models.loan import Loan
from app.schemas.loan import (
    LoanCreate,
    LoanUpdate,
    LoanResponse,
    LoanSummaryStats
)
from app.utils.security import get_current_user

router = APIRouter(prefix="/loans", tags=["Loan Management"])

@router.get("", response_model=List[LoanResponse])
def get_user_loans(
    search: Optional[str] = Query(None, description="Search by lender name or account reference"),
    status_filter: Optional[str] = Query(None, alias="status", description="Filter by status (Active, Overdue, Settled, Closed, etc.)"),
    loan_type: Optional[str] = Query(None, description="Filter by loan type"),
    sort_by: Optional[str] = Query("outstanding_balance", description="Field to sort by (outstanding_balance, overdue_days, lender_name, monthly_emi, created_at)"),
    sort_order: Optional[str] = Query("desc", description="Sort order: asc or desc"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve all loan accounts belonging strictly to the authenticated user with optional filtering and sorting."""
    query = db.query(Loan).filter(Loan.user_id == current_user.id)

    if search:
        search_term = f"%{search.strip()}%"
        query = query.filter((Loan.lender_name.ilike(search_term)) | (Loan.account_reference.ilike(search_term)))

    if status_filter:
        query = query.filter(Loan.status.ilike(status_filter.strip()))

    if loan_type:
        query = query.filter(Loan.loan_type.ilike(loan_type.strip()))

    # Sorting
    sort_col = getattr(Loan, sort_by, Loan.outstanding_balance)
    if sort_order.lower() == "asc":
        query = query.order_by(asc(sort_col))
    else:
        query = query.order_by(desc(sort_col))

    loans = query.all()
    
    # Map with masked account reference
    results = []
    for loan in loans:
        resp = LoanResponse(
            id=loan.id,
            user_id=loan.user_id,
            lender_name=loan.lender_name,
            loan_type=loan.loan_type,
            account_reference=loan.account_reference,
            masked_account_reference=loan.masked_account_reference,
            original_amount=loan.original_amount,
            outstanding_balance=loan.outstanding_balance,
            monthly_emi=loan.monthly_emi,
            interest_rate=loan.interest_rate,
            overdue_days=loan.overdue_days,
            missed_installments_amount=loan.missed_installments_amount,
            start_date=loan.start_date,
            next_due_date=loan.next_due_date,
            status=loan.status,
            notes=loan.notes,
            created_at=loan.created_at,
            updated_at=loan.updated_at
        )
        results.append(resp)
    return results

@router.get("/summary/stats", response_model=LoanSummaryStats)
def get_loan_summary_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Calculate aggregate statistics across all loan records for the user."""
    loans = db.query(Loan).filter(Loan.user_id == current_user.id).all()
    
    total_outstanding = sum(l.outstanding_balance for l in loans if l.status not in ["Settled", "Closed"])
    total_monthly_emi = sum(l.monthly_emi for l in loans if l.status not in ["Settled", "Closed"])
    total_loans = len(loans)
    active_loans_count = sum(1 for l in loans if l.status in ["Active", "Overdue", "In Negotiation"])
    overdue_loans_count = sum(1 for l in loans if (l.overdue_days > 0 or l.status == "Overdue") and l.status not in ["Settled", "Closed"])
    critical_loans_count = sum(1 for l in loans if l.overdue_days >= 90 and l.status not in ["Settled", "Closed"])
    settled_loans_count = sum(1 for l in loans if l.status in ["Settled", "Closed"])

    return LoanSummaryStats(
        total_outstanding=round(total_outstanding, 2),
        total_monthly_emi=round(total_monthly_emi, 2),
        total_loans=total_loans,
        active_loans_count=active_loans_count,
        overdue_loans_count=overdue_loans_count,
        critical_loans_count=critical_loans_count,
        settled_loans_count=settled_loans_count
    )

@router.post("", response_model=LoanResponse, status_code=status.HTTP_201_CREATED)
def create_loan(
    req: LoanCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new loan record tied to the current authenticated user."""
    # Determine default status if overdue_days is provided
    calc_status = req.status or "Active"
    if (req.overdue_days or 0) >= 90 and calc_status == "Active":
        calc_status = "Overdue"
    elif (req.overdue_days or 0) > 0 and calc_status == "Active":
        calc_status = "Overdue"

    new_loan = Loan(
        user_id=current_user.id,
        lender_name=req.lender_name.strip(),
        loan_type=req.loan_type.strip(),
        account_reference=req.account_reference.strip(),
        original_amount=req.original_amount,
        outstanding_balance=req.outstanding_balance,
        monthly_emi=req.monthly_emi,
        interest_rate=req.interest_rate or 0.0,
        overdue_days=req.overdue_days or 0,
        missed_installments_amount=req.missed_installments_amount or 0.0,
        start_date=req.start_date,
        next_due_date=req.next_due_date,
        status=calc_status,
        notes=req.notes
    )
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)

    return LoanResponse(
        id=new_loan.id,
        user_id=new_loan.user_id,
        lender_name=new_loan.lender_name,
        loan_type=new_loan.loan_type,
        account_reference=new_loan.account_reference,
        masked_account_reference=new_loan.masked_account_reference,
        original_amount=new_loan.original_amount,
        outstanding_balance=new_loan.outstanding_balance,
        monthly_emi=new_loan.monthly_emi,
        interest_rate=new_loan.interest_rate,
        overdue_days=new_loan.overdue_days,
        missed_installments_amount=new_loan.missed_installments_amount,
        start_date=new_loan.start_date,
        next_due_date=new_loan.next_due_date,
        status=new_loan.status,
        notes=new_loan.notes,
        created_at=new_loan.created_at,
        updated_at=new_loan.updated_at
    )

@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan_by_id(
    loan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve loan details. Returns 404 if the loan does not exist or belongs to another user."""
    loan = db.query(Loan).filter(Loan.id == loan_id, Loan.user_id == current_user.id).first()
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan account not found or access unauthorized."
        )

    return LoanResponse(
        id=loan.id,
        user_id=loan.user_id,
        lender_name=loan.lender_name,
        loan_type=loan.loan_type,
        account_reference=loan.account_reference,
        masked_account_reference=loan.masked_account_reference,
        original_amount=loan.original_amount,
        outstanding_balance=loan.outstanding_balance,
        monthly_emi=loan.monthly_emi,
        interest_rate=loan.interest_rate,
        overdue_days=loan.overdue_days,
        missed_installments_amount=loan.missed_installments_amount,
        start_date=loan.start_date,
        next_due_date=loan.next_due_date,
        status=loan.status,
        notes=loan.notes,
        created_at=loan.created_at,
        updated_at=loan.updated_at
    )

@router.put("/{loan_id}", response_model=LoanResponse)
def update_loan(
    loan_id: int,
    req: LoanUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update loan details for the authenticated user."""
    loan = db.query(Loan).filter(Loan.id == loan_id, Loan.user_id == current_user.id).first()
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan account not found or access unauthorized."
        )

    update_data = req.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        if val is not None:
            setattr(loan, field, val)

    db.commit()
    db.refresh(loan)

    return LoanResponse(
        id=loan.id,
        user_id=loan.user_id,
        lender_name=loan.lender_name,
        loan_type=loan.loan_type,
        account_reference=loan.account_reference,
        masked_account_reference=loan.masked_account_reference,
        original_amount=loan.original_amount,
        outstanding_balance=loan.outstanding_balance,
        monthly_emi=loan.monthly_emi,
        interest_rate=loan.interest_rate,
        overdue_days=loan.overdue_days,
        missed_installments_amount=loan.missed_installments_amount,
        start_date=loan.start_date,
        next_due_date=loan.next_due_date,
        status=loan.status,
        notes=loan.notes,
        created_at=loan.created_at,
        updated_at=loan.updated_at
    )

@router.delete("/{loan_id}", status_code=status.HTTP_200_OK)
def delete_loan(
    loan_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a loan record belonging to the authenticated user."""
    loan = db.query(Loan).filter(Loan.id == loan_id, Loan.user_id == current_user.id).first()
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan account not found or access unauthorized."
        )

    db.delete(loan)
    db.commit()
    return {"message": "Loan record deleted successfully.", "loan_id": loan_id}
