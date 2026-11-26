import logging
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.loan import Loan
from app.models.repayment import RepaymentRecord
from app.models.negotiation import NegotiationDocument, DocumentVersion
from app.models.analysis import SettlementAnalysis
from app.utils.security import hash_password
from app.services.financial_calc import run_full_financial_analysis
from app.services.gemini_service import generate_settlement_guidance
from app.schemas.analysis import SettlementInput

logger = logging.getLogger(__name__)

DEMO_EMAIL = "demo.borrower@example.com"
DEMO_PASS = "DemoPassword123!"

def seed_demo_data(db: Session):
    """
    Seeds pre-populated demo user, loans, repayments, and documents if missing.
    Ensures seamless one-click demo experience.
    """
    try:
        # 1. Ensure live.demo user password works
        live_demo = db.query(User).filter(User.email == "live.demo@example.com").first()
        if live_demo:
            live_demo.hashed_password = hash_password(DEMO_PASS)
            db.commit()

        # 2. Check demo.borrower user
        demo_user = db.query(User).filter(User.email == DEMO_EMAIL).first()
        if not demo_user:
            demo_user = User(
                email=DEMO_EMAIL,
                hashed_password=hash_password(DEMO_PASS),
                full_name="David Miller",
                phone="(555) 234-5678",
                monthly_income=4500.0,
                essential_expenses=2600.0,
                current_savings=5000.0,
                is_active=True
            )
            db.add(demo_user)
            db.commit()
            db.refresh(demo_user)
        else:
            # Refresh password to ensure it matches DEMO_PASS
            demo_user.hashed_password = hash_password(DEMO_PASS)
            db.commit()

        # 3. Check and create loans and repayments if missing
        existing_loans_count = db.query(Loan).filter(Loan.user_id == demo_user.id).count()
        if existing_loans_count == 0:
            loans_data = [
                {
                    "lender_name": "Chase Bank",
                    "loan_type": "Credit Card",
                    "account_reference": "CH-90218844",
                    "original_amount": 14500.0,
                    "outstanding_balance": 11200.0,
                    "monthly_emi": 395.0,
                    "interest_rate": 24.9,
                    "overdue_days": 75,
                    "missed_installments_amount": 790.0,
                    "start_date": "2024-03-15",
                    "next_due_date": "2026-11-20",
                    "status": "Overdue",
                    "notes": "Unsecured credit card. Overdue by 75 days; collection letters initiated."
                },
                {
                    "lender_name": "Wells Fargo Bank",
                    "loan_type": "Personal Loan",
                    "account_reference": "WF-88991122",
                    "original_amount": 28000.0,
                    "outstanding_balance": 21400.0,
                    "monthly_emi": 620.0,
                    "interest_rate": 15.2,
                    "overdue_days": 45,
                    "missed_installments_amount": 620.0,
                    "start_date": "2023-09-01",
                    "next_due_date": "2026-11-15",
                    "status": "Overdue",
                    "notes": "Fixed unsecured loan. High interest rate contributing to monthly cash deficit."
                },
                {
                    "lender_name": "Ally Financial",
                    "loan_type": "Auto Loan",
                    "account_reference": "AL-44552200",
                    "original_amount": 22000.0,
                    "outstanding_balance": 13800.0,
                    "monthly_emi": 410.0,
                    "interest_rate": 7.9,
                    "overdue_days": 0,
                    "missed_installments_amount": 0.0,
                    "start_date": "2024-01-10",
                    "next_due_date": "2026-11-25",
                    "status": "Active",
                    "notes": "Secured vehicle financing. Kept current to prevent vehicle repossession."
                },
                {
                    "lender_name": "Discover Financial Services",
                    "loan_type": "Credit Card",
                    "account_reference": "DC-66778899",
                    "original_amount": 9500.0,
                    "outstanding_balance": 0.0,
                    "monthly_emi": 0.0,
                    "interest_rate": 21.0,
                    "overdue_days": 0,
                    "missed_installments_amount": 0.0,
                    "start_date": "2023-05-20",
                    "next_due_date": None,
                    "status": "Settled",
                    "notes": "Settled for $4,200 lump sum under hardship agreement (saved $5,300). No Dues Certificate received."
                }
            ]

            created_loans = []
            for l_data in loans_data:
                loan = Loan(user_id=demo_user.id, **l_data)
                db.add(loan)
                created_loans.append(loan)
            db.commit()

            for l in created_loans:
                db.refresh(l)

            wells_loan = next(l for l in created_loans if l.lender_name == "Wells Fargo Bank")
            ally_loan = next(l for l in created_loans if l.lender_name == "Ally Financial")
            discover_loan = next(l for l in created_loans if l.lender_name == "Discover Financial Services")

            # Add Repayment Records
            repayments_data = [
                RepaymentRecord(
                    user_id=demo_user.id,
                    loan_id=discover_loan.id,
                    payment_type="Settlement Lump Sum",
                    amount_paid=4200.0,
                    payment_date="2026-10-15",
                    reference_number="SETTLE-DISC-991",
                    notes="One-time settlement payment executed as per signed bank hardship letter.",
                    remaining_balance_after=0.0
                ),
                RepaymentRecord(
                    user_id=demo_user.id,
                    loan_id=ally_loan.id,
                    payment_type="Regular EMI",
                    amount_paid=410.0,
                    payment_date="2026-11-01",
                    reference_number="ACH-ALLY-881",
                    notes="Auto-debit regular monthly installment.",
                    remaining_balance_after=13800.0
                ),
                RepaymentRecord(
                    user_id=demo_user.id,
                    loan_id=wells_loan.id,
                    payment_type="Regular EMI",
                    amount_paid=620.0,
                    payment_date="2026-10-01",
                    reference_number="ACH-WF-332",
                    notes="Monthly installment paid.",
                    remaining_balance_after=21400.0
                )
            ]
            db.add_all(repayments_data)
            db.commit()

        chase_loan = db.query(Loan).filter(Loan.user_id == demo_user.id, Loan.lender_name == "Chase Bank").first()

        # 4. Check and create Settlement Analysis if missing
        existing_analyses_count = db.query(SettlementAnalysis).filter(SettlementAnalysis.user_id == demo_user.id).count()
        if existing_analyses_count == 0 and chase_loan:
            inp = SettlementInput(
                loan_id=chase_loan.id,
                lender_name=chase_loan.lender_name,
                loan_type=chase_loan.loan_type,
                account_reference=chase_loan.account_reference,
                current_outstanding=chase_loan.outstanding_balance,
                monthly_income=demo_user.monthly_income,
                essential_expenses=demo_user.essential_expenses,
                total_monthly_emi=395.0,
                other_debt_payments=1030.0,
                current_savings=demo_user.current_savings,
                overdue_days=chase_loan.overdue_days,
                borrower_hardship_reason="Documented medical expenses and temporary reduction in overtime income."
            )
            calc_results = run_full_financial_analysis(inp)
            metrics = calc_results["metrics"]
            scenarios = calc_results["scenarios"]
            guidance = generate_settlement_guidance(inp, metrics, scenarios)

            analysis = SettlementAnalysis(
                user_id=demo_user.id,
                loan_id=chase_loan.id,
                input_snapshot=inp.model_dump(),
                metrics_snapshot=metrics.model_dump(),
                scenarios_snapshot=[s.model_dump() for s in scenarios],
                ai_guidance=guidance.model_dump(),
                stress_level=metrics.stress_level
            )
            db.add(analysis)
            db.commit()

        # 5. Check and create Sample Negotiation Letter if missing
        existing_docs_count = db.query(NegotiationDocument).filter(NegotiationDocument.user_id == demo_user.id).count()
        if existing_docs_count == 0 and chase_loan:
            sample_letter_content = (
                "David Miller\n"
                "Email: demo.borrower@example.com | Phone: (555) 234-5678\n\n"
                "Date: November 12, 2026\n\n"
                "To:\n"
                "Loss Mitigation & Hardship Settlement Department\n"
                "Chase Bank\n"
                "Account Reference: CH-90218844\n\n"
                "Subject: Formal Settlement Proposal - Account CH-90218844\n\n"
                "Dear Hardship Committee,\n\n"
                "I am writing to formally propose a mutually agreeable settlement to resolve the outstanding balance of $11,200.00 "
                "on my credit card account (CH-90218844). Over the past several months, unexpected medical expenses and reduced overtime "
                "earnings have placed severe strain on my household budget.\n\n"
                "Despite these constraints, I am eager to resolve this obligation in good faith. I have secured temporary family assistance "
                "and can offer a one-time lump-sum settlement of $5,600.00 (50% of the current balance) to satisfy this debt in full.\n\n"
                "Please confirm your acceptance in writing on official Chase letterhead detailing that this payment will constitute full and final satisfaction "
                "of the account with no remaining balance.\n\n"
                "Sincerely,\n"
                "David Miller"
            )
            doc = NegotiationDocument(
                user_id=demo_user.id,
                loan_id=chase_loan.id,
                document_type="Settlement Request Letter (One-Time Lump Sum Offer)",
                tone="Formal",
                subject="Formal Settlement Proposal - Account CH-90218844",
                content=sample_letter_content,
                input_snapshot={
                    "loan_id": chase_loan.id,
                    "lender_name": "Chase Bank",
                    "account_reference": "CH-90218844",
                    "current_outstanding": 11200.0,
                    "document_type": "Settlement Request Letter (One-Time Lump Sum Offer)",
                    "tone": "Formal",
                    "hardship_reason": "Medical expenses and reduced overtime earnings."
                },
                version=1
            )
            db.add(doc)
            db.commit()
            db.refresh(doc)

            ver = DocumentVersion(
                document_id=doc.id,
                version_number=1,
                subject=doc.subject,
                content=doc.content,
                change_summary="Pre-generated initial hardship settlement letter"
            )
            db.add(ver)
            db.commit()

        logger.info("Demo user, loans, repayments, and documents successfully seeded.")
    except Exception as e:
        db.rollback()
        logger.error(f"Error seeding demo data: {e}")
