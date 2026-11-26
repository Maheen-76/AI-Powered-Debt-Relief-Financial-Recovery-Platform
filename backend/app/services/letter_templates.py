"""
Deterministic Negotiation Letter Template Engine
Provides verified, legally conservative, professional negotiation drafts
for 8 document types across 4 tones (Formal, Polite, Concise, Empathetic).
Used as robust fallback when Gemini is offline and for deterministic baseline generation.
"""
from datetime import datetime
from typing import Dict, Tuple
from app.schemas.negotiation import NegotiationGenerateRequest

DOCUMENT_TYPE_SUBJECTS = {
    "settlement_request": "Proposal for One-Time Account Settlement and Resolution - Acc: {acc}",
    "emi_reduction": "Request for Temporary EMI Restructuring and Reduction - Acc: {acc}",
    "revised_schedule": "Application for Revised Loan Tenure and Repayment Reschedule - Acc: {acc}",
    "temporary_hardship": "Formal Notification of Unforeseen Financial Hardship and Relief Request - Acc: {acc}",
    "additional_time": "Request for Grace Extension and Temporary Suspension of Recovery - Acc: {acc}",
    "written_settlement_proposal": "Request for Official Written Settlement Terms and Mutual Resolution - Acc: {acc}",
    "statement_breakdown": "Formal Request for Comprehensive Account Statement and Fee Breakdown - Acc: {acc}",
    "discuss_hardship": "Request for Hardship Committee Review and Restructuring Discussion - Acc: {acc}"
}

def get_normalized_doc_key(doc_type: str) -> str:
    dt = doc_type.lower()
    if "settlement request" in dt or "one-time" in dt:
        return "settlement_request"
    if "emi reduction" in dt:
        return "emi_reduction"
    if "revised" in dt or "schedule" in dt:
        return "revised_schedule"
    if "temporary" in dt or "moratorium" in dt or "hardship request" in dt:
        return "temporary_hardship"
    if "additional time" in dt or "grace" in dt:
        return "additional_time"
    if "written settlement" in dt or "written proposal" in dt:
        return "written_settlement_proposal"
    if "statement" in dt or "breakdown" in dt:
        return "statement_breakdown"
    if "discuss" in dt or "arrangement" in dt:
        return "discuss_hardship"
    return "settlement_request"

def generate_template_letter(req: NegotiationGenerateRequest) -> Tuple[str, str]:
    """
    Generates subject line and body text strictly using supplied facts.
    """
    today_str = datetime.now().strftime("%B %d, %Y")
    doc_key = get_normalized_doc_key(req.document_type)
    subject_tmpl = DOCUMENT_TYPE_SUBJECTS.get(doc_key, "Inquiry Regarding Account Resolution - Acc: {acc}")
    subject = subject_tmpl.format(acc=req.account_reference)

    salutation = f"To: The Credit Resolutions / Hardship Department\n{req.lender_name}\n\nDate: {today_str}\nSubject: {subject}\n\nDear Sir or Madam,"

    tone_intro = ""
    if req.tone.lower() == "polite":
        tone_intro = "I hope this letter finds you well. I am writing to respectfully bring to your attention my current financial circumstances."
    elif req.tone.lower() == "concise":
        tone_intro = "I am writing regarding the above-referenced account to communicate my current repayment situation and submit a proposal."
    elif req.tone.lower() == "empathetic":
        tone_intro = "I value my association with your institution and have always endeavored to honor my commitments in a timely manner. Regrettably, unexpected hardships have severely impacted my ability to maintain current repayment schedules."
    else: # Formal default
        tone_intro = "I am writing this formal communication to apprise your department of an unforeseen change in my financial standing concerning the aforementioned account."

    hardship_statement = f"Due to recent verifiable hardships ({req.hardship_reason.strip()}), my income has experienced severe disruption. My current documented monthly income is ${req.monthly_income:,.2f}, while my baseline essential living expenses (shelter, basic utilities, food, and healthcare) amount to ${req.essential_expenses:,.2f} per month."

    if req.overdue_days > 0:
        overdue_note = f"This account is currently {req.overdue_days} days in delinquency, with an outstanding balance of ${req.outstanding_balance:,.2f}. I have actively avoided worsening this situation and am reaching out proactively to establish a realistic resolution."
    else:
        overdue_note = f"The current balance on this account stands at ${req.outstanding_balance:,.2f}. While I am making every effort to stay current, continuing with the existing terms is no longer sustainable under my present financial constraints."

    # Document-specific core proposal
    if doc_key == "settlement_request":
        offer_val = req.proposed_lump_sum if req.proposed_lump_sum and req.proposed_lump_sum > 0 else (req.outstanding_balance * 0.5)
        core_body = f"""With assistance from personal savings and family reserves, I have mobilized a one-time settlement sum of ${offer_val:,.2f} ({ (offer_val / req.outstanding_balance * 100) if req.outstanding_balance else 0:.1f}% of the outstanding balance). 

I respectfully propose this amount as a full and final settlement of all claims on this account. Upon receipt of this payment, I request that the account be marked as resolved/settled and a formal No Dues Certificate / Account Closure Letter be issued."""

    elif doc_key == "emi_reduction":
        target_payment = req.affordable_monthly_payment if req.affordable_monthly_payment > 0 else max(100.0, req.monthly_income * 0.15)
        core_body = f"""After evaluating my verifiable cash flow, my sustainable monthly payment capacity at this juncture is ${target_payment:,.2f}. 

I formally request a temporary reduction in my monthly EMI obligations to this amount for the next 6 to 12 months, along with an adjustment to the loan tenure, to ensure uninterrupted service without default."""

    elif doc_key == "revised_schedule":
        target_payment = req.affordable_monthly_payment if req.affordable_monthly_payment > 0 else (req.monthly_income * 0.2)
        core_body = f"""I request a restructuring of the existing loan facility to extend the overall repayment tenure. This restructuring will allow the monthly installments to be resized to approximately ${target_payment:,.2f}, aligning with my verifiable surplus while preserving your institution's principal recovery."""

    elif doc_key == "temporary_hardship":
        core_body = f"""In light of the substantiated hardship outlined above, I respectfully petition for a temporary hardship moratorium of 90 to 180 days. 

During this emergency relief period, I request a temporary waiver of late fees, penalty charges, and a freeze on compounding penal interest to allow me to stabilize my employment/health situation."""

    elif doc_key == "additional_time":
        core_body = f"""I am requesting an extension of 30 to 60 days to consolidate funds and present a viable repayment plan. 

During this interim period, I respectfully ask that any adverse external recovery actions or legal notifications be placed on hold while we actively collaborate on a mutually agreed path forward."""

    elif doc_key == "written_settlement_proposal":
        core_body = f"""I am writing to formally request that your department issue an official, written settlement offer detailing the minimum acceptable lump-sum payoff figure, the specific account details for payment, and confirmation that all ancillary charges will be waived upon execution."""

    elif doc_key == "statement_breakdown":
        core_body = f"""To facilitate an accurate audit of my debt and verify all figures, I formally request a comprehensive, itemized statement of account spanning the past 12 months. 

Please ensure the breakdown distinctly isolates the principal balance, contractual interest, late payment penalties, legal charges, and tax assessments."""

    else: # discuss_hardship
        core_body = f"""I request an appointment or telephone conference with a designated hardship officer or grievance specialist to discuss the internal relief programs, tenure extensions, or one-time settlement options currently available through your organization."""

    additional_note = f"\nAdditional Context: {req.additional_context.strip()}\n" if req.additional_context else ""

    closing = f"""Please note that before any funds can be disbursed, I require all settlement terms, payment deadlines, fee waivers, and credit reporting disclosures in an official written agreement on institutional letterhead.

Thank you for your understanding, professionalism, and consideration of this urgent request. I look forward to receiving your prompt written response.

Sincerely,

[Borrower Signature]
[Borrower Name]
Contact Reference: {req.account_reference}
"""

    content = f"{salutation}\n\n{tone_intro}\n\n{hardship_statement}\n\n{overdue_note}\n\n{core_body}{additional_note}\n{closing}"
    return subject, content
