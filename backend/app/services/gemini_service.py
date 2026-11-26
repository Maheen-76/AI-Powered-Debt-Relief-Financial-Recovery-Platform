"""
Google Gemini AI Integration Service
Uses the official google-genai SDK for personalized financial insights,
negotiation tactics, and professional negotiation letter drafting.
Includes a fully deterministic fallback engine when API keys are unconfigured or when quota/network errors occur.
"""
import json
import logging
from typing import Tuple, List, Dict, Any, Optional
from app.config import settings
from app.schemas.analysis import SettlementInput, CalculatedMetrics, ScenarioDetail, AIGuidance
from app.schemas.negotiation import NegotiationGenerateRequest
from app.services.letter_templates import generate_template_letter

logger = logging.getLogger(__name__)

# Fallback disclaimers
FALLBACK_DISCLAIMER = (
    "AI assistance currently operating in deterministic expert fallback mode "
    "(API key not configured or service temporarily unreachable). "
    "All financial metrics, stress analyses, and scenarios are mathematically validated."
)

GEMINI_DISCLAIMER = (
    "AI-generated financial recovery insights and negotiation guidance are for informational and planning purposes only. "
    "These do not constitute legal, tax, credit-bureau, or formal financial advice. "
    "Lender approval is subject to institutional policy and individual credit evaluation."
)

def get_genai_client():
    """Initializes and returns the official google.genai Client if key is configured."""
    api_key = settings.GEMINI_API_KEY.strip() if settings.GEMINI_API_KEY else ""
    if not api_key:
        return None
    try:
        from google import genai
        return genai.Client(api_key=api_key)
    except Exception as e:
        logger.warning(f"Failed to initialize google-genai client: {e}")
        return None

def generate_fallback_settlement_guidance(
    input_data: SettlementInput,
    metrics: CalculatedMetrics,
    scenarios: List[ScenarioDetail]
) -> AIGuidance:
    """Generates detailed deterministic expert guidance when Gemini is unreachable."""
    stress = metrics.stress_level
    surplus = metrics.monthly_surplus

    if stress == "Critical":
        summary = (
            f"Your financial profile indicates acute stress with a monthly deficit of ${abs(surplus):,.2f} "
            f"and an EMI-to-income ratio of {metrics.emi_to_income_ratio:.1f}%. "
            "Prioritize securing immediate hardship forbearance or aggressive lump-sum settlement while protecting essential food, housing, and medical reserves."
        )
        strategy = [
            "Do not exhaust all savings: retain at least $1,500 to $2,500 for emergency medical and survival expenses.",
            "Offer a conservative lump sum (Scenario 1) citing documented loss of income or unavoidable emergencies.",
            "Request a complete freeze on punitive interest and late penalties while negotiations are underway.",
            "Consolidate communication in writing to avoid high-pressure telephone collection tactics."
        ]
    elif stress == "High":
        summary = (
            f"Your current debt obligations consume {metrics.emi_to_income_ratio:.1f}% of your monthly earnings, "
            f"leaving an insufficient surplus (${surplus:,.2f}). "
            "A structured 3-month compromise (Scenario 2) offers the best balance between debt forgiveness and monthly budget sustainability."
        )
        strategy = [
            "Present a balanced 3-installment settlement (Scenario 2) to increase the likelihood of credit committee approval.",
            "Demonstrate current bank statements showing verified living expenses to justify the proposed discount.",
            "Negotiate for a written commitment that no civil collection proceedings will be initiated during the installment plan."
        ]
    elif stress == "Moderate":
        summary = (
            f"Your finances maintain a modest monthly buffer (${surplus:,.2f}), but an EMI burden of {metrics.emi_to_income_ratio:.1f}% "
            "threatens long-term stability. Consider restructuring terms or requesting interest waivers to accelerate debt payoff."
        )
        strategy = [
            "Leverage Scenario 2 or Scenario 3 to protect your credit score from permanent severe delinquency marks.",
            "Request that the lender report the account as 'Paid in Full / Closed' in exchange for a higher settlement percentage.",
            "Inquire about temporary interest rate reductions or tenure extensions before committing to a permanent settlement write-down."
        ]
    else:
        summary = (
            f"Your cash flow is relatively resilient with a positive surplus of ${surplus:,.2f} and an EMI ratio of {metrics.emi_to_income_ratio:.1f}%. "
            "You have substantial room to negotiate loan restructuring, tenure extensions, or interest rate reductions without suffering severe credit write-offs."
        )
        strategy = [
            "Target a tenure extension or waiver of penal fees rather than a distressed settlement to keep your credit history intact.",
            "Pay down high-interest balances aggressively using the debt avalanche technique."
        ]

    talking_points = [
        f"Verifiable financial snapshot: Documented monthly income of ${input_data.monthly_income:,.2f} vs unavoidable basic expenses of ${input_data.essential_expenses:,.2f}.",
        f"Demonstrated good faith: Ready to allocate ${metrics.affordable_settlement_min:,.2f} - ${metrics.affordable_settlement_max:,.2f} immediately upon receipt of a written settlement agreement.",
        "Requesting formal relief under standard institutional hardship and NPA resolution guidelines."
    ]

    action_plan = [
        "Audit and gather documentation: pay stubs, bank statements, medical records, or layoff notices.",
        "Submit the official negotiation letter (generated in the Negotiation Letters module) via registered post and official email.",
        "Do NOT disburse any money until you have a signed settlement agreement on official lender letterhead.",
        "Obtain a formal No Dues Certificate (NDC) and ensure credit bureaus reflect the agreed status within 45 days."
    ]

    questions_to_ask = [
        "What is the exact net principal payoff amount excluding accumulated late fees and penalty charges?",
        "Will this agreement be issued on official company letterhead with an authorized signatory?",
        "How will this resolution be reported to credit rating bureaus (e.g. 'Settled', 'Paid in Full', or 'Written Off')?",
        "What is the exact deadline to remit funds once the settlement letter is countersigned?",
        "Will the lender guarantee the withdrawal of all collection agencies and legal notices upon initial payment?"
    ]

    return AIGuidance(
        executive_summary=summary,
        personalized_strategy=strategy,
        lender_talking_points=talking_points,
        recommended_action_plan=action_plan,
        questions_to_ask_lender=questions_to_ask,
        is_ai_generated=False,
        ai_disclaimer=FALLBACK_DISCLAIMER
    )

def generate_settlement_guidance(
    input_data: SettlementInput,
    metrics: CalculatedMetrics,
    scenarios: List[ScenarioDetail]
) -> AIGuidance:
    """
    Calls Gemini API with structured financial context to generate tailored guidance.
    Falls back gracefully if API is unconfigured, times out, or fails.
    """
    client = get_genai_client()
    if not client:
        return generate_fallback_settlement_guidance(input_data, metrics, scenarios)

    prompt = f"""
You are a senior financial recovery analyst and credit counselor.
Analyze this borrower's verified financial metrics and provide structured, highly practical debt settlement guidance.

Strict Compliance Requirements:
- Do NOT perform arithmetic or alter the numbers. The numbers below are deterministic and verified.
- Rely ONLY on the provided financial parameters.
- Provide objective, legally conservative, realistic guidance.
- Output ONLY valid JSON matching the specified schema.

Borrower Financial Profile:
- Outstanding Debt: ${input_data.current_outstanding:,.2f}
- Monthly Verifiable Income: ${input_data.monthly_income:,.2f}
- Essential Living Expenses: ${input_data.essential_expenses:,.2f}
- Monthly Surplus: ${metrics.monthly_surplus:,.2f}
- EMI to Income Ratio: {metrics.emi_to_income_ratio:.1f}%
- Debt to Income (DTI): {metrics.debt_to_income_ratio:.1f}%
- Financial Stress Level: {metrics.stress_level} (Score: {metrics.stress_score}/100)
- Overdue Duration: {input_data.overdue_days} days
- Available Emergency Buffer: ${metrics.recommended_emergency_buffer:,.2f}
- Feasible Settlement Range: ${metrics.affordable_settlement_min:,.2f} - ${metrics.affordable_settlement_max:,.2f}
- Borrower Stated Hardship Reason: {input_data.borrower_hardship_reason or 'General financial contraction'}

Output MUST be a single JSON object with these exact keys:
{{
  "executive_summary": "Concise 2-3 sentence overview of their debt situation and primary recommendation",
  "personalized_strategy": ["Strategy point 1", "Strategy point 2", "Strategy point 3"],
  "lender_talking_points": ["Talking point 1", "Talking point 2", "Talking point 3"],
  "recommended_action_plan": ["Action step 1", "Action step 2", "Action step 3", "Action step 4"],
  "questions_to_ask_lender": ["Question 1", "Question 2", "Question 3", "Question 4"]
}}
"""

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
        text = response.text.strip()
        # Clean JSON markdown if wrapped in ```json ... ```
        if text.startswith("```"):
            lines = text.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()

        data = json.loads(text)
        return AIGuidance(
            executive_summary=data.get("executive_summary", "Comprehensive settlement analysis completed."),
            personalized_strategy=data.get("personalized_strategy", []),
            lender_talking_points=data.get("lender_talking_points", []),
            recommended_action_plan=data.get("recommended_action_plan", []),
            questions_to_ask_lender=data.get("questions_to_ask_lender", []),
            is_ai_generated=True,
            ai_disclaimer=GEMINI_DISCLAIMER
        )
    except Exception as e:
        logger.warning(f"Gemini API call failed or timed out: {e}. Falling back to deterministic engine.")
        return generate_fallback_settlement_guidance(input_data, metrics, scenarios)

def generate_negotiation_letter_ai(req: NegotiationGenerateRequest) -> Tuple[str, str, bool]:
    """
    Generates a negotiation letter using Gemini if available, or deterministic template engine.
    Returns (subject, content, is_ai_generated).
    """
    client = get_genai_client()
    if not client:
        subj, body = generate_template_letter(req)
        return subj, body, False

    prompt = f"""
You are a professional legal communications specialist specializing in banking hardship requests and debt resolution letters.
Draft a professional negotiation letter on behalf of a borrower to their lender.

Strict Rules:
- Rely strictly on the facts supplied below. Never invent names, debts, dates, illnesses, or previous interactions.
- Never make false legal claims, threats, or guarantee that the offer will be accepted.
- Clearly differentiate between an offer/request and a completed settlement agreement.
- Maintain the chosen tone: {req.tone}.
- Emphasize that all agreements must be issued in writing on official lender letterhead before payment.

Details:
- Lender Name: {req.lender_name}
- Loan Type: {req.loan_type}
- Account Reference: {req.account_reference}
- Current Outstanding Balance: ${req.outstanding_balance:,.2f}
- Overdue Duration: {req.overdue_days} days
- Monthly Income: ${req.monthly_income:,.2f}
- Essential Expenses: ${req.essential_expenses:,.2f}
- Document Type: {req.document_type}
- Tone: {req.tone}
- Hardship Reason: {req.hardship_reason}
- Proposed Lump-Sum Settlement (if applicable): ${req.proposed_lump_sum or 0:,.2f}
- Sustainable Monthly Payment: ${req.affordable_monthly_payment:,.2f}
- Additional Borrower Notes: {req.additional_context or 'None'}

Output JSON format:
{{
  "subject": "Clear, professional subject line including account reference",
  "content": "Complete, beautifully formatted letter text including salutation, body paragraphs, and professional closing."
}}
"""

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
        text = response.text.strip()
        if text.startswith("```"):
            lines = text.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()

        data = json.loads(text)
        return data.get("subject", f"Hardship Request - Acc: {req.account_reference}"), data.get("content", ""), True
    except Exception as e:
        logger.warning(f"Gemini letter generation failed: {e}. Using deterministic template.")
        subj, body = generate_template_letter(req)
        return subj, body, False
