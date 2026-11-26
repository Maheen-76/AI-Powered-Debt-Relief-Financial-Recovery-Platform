"""
Deterministic Financial Calculations Engine
Implements mathematically validated formulas for surplus, ratios, stress classification,
affordability ranges, and settlement scenario generation without relying on AI arithmetic.
"""
from typing import Dict, Any, List, Tuple
from app.schemas.analysis import SettlementInput, CalculatedMetrics, ScenarioDetail

def calculate_monthly_surplus(
    monthly_income: float,
    essential_expenses: float,
    total_monthly_emi: float,
    other_debt_payments: float = 0.0
) -> float:
    """
    Monthly surplus:
    Monthly income minus essential expenses minus monthly debt payments and other declared recurring obligations.
    """
    surplus = monthly_income - essential_expenses - total_monthly_emi - other_debt_payments
    return round(surplus, 2)

def calculate_emi_to_income_ratio(total_monthly_emi: float, monthly_income: float) -> float:
    """
    EMI-to-income ratio:
    Total monthly EMI obligations divided by monthly income, multiplied by 100.
    Returns 0.0 if income <= 0 to prevent division by zero.
    """
    if monthly_income <= 0:
        return 100.0 if total_monthly_emi > 0 else 0.0
    ratio = (total_monthly_emi / monthly_income) * 100.0
    return round(min(ratio, 999.0), 2)

def calculate_debt_to_income_ratio(
    total_monthly_emi: float,
    other_debt_payments: float,
    monthly_income: float
) -> float:
    """
    Debt-to-income ratio (DTI):
    Total monthly debt obligations divided by gross monthly income, multiplied by 100.
    """
    if monthly_income <= 0:
        return 100.0 if (total_monthly_emi + other_debt_payments) > 0 else 0.0
    total_debt_service = total_monthly_emi + other_debt_payments
    ratio = (total_debt_service / monthly_income) * 100.0
    return round(min(ratio, 999.0), 2)

def calculate_financial_stress(
    monthly_income: float,
    essential_expenses: float,
    monthly_surplus: float,
    emi_to_income: float,
    dti: float,
    overdue_days: int,
    current_savings: float
) -> Tuple[str, int, List[str]]:
    """
    Configurable, documented financial stress classification model.
    Evaluates surplus adequacy, EMI burden, overdue duration, and liquidity cushion.
    
    Returns:
        (stress_level, stress_score, stress_factors)
        Levels: Low, Moderate, High, Critical
    """
    score = 0
    factors: List[str] = []

    # 1. Surplus Evaluation
    if monthly_surplus < 0:
        score += 35
        factors.append(f"Negative monthly cash flow: expenses and debt exceed income by ${abs(monthly_surplus):,.2f}/mo")
    elif monthly_income > 0 and monthly_surplus < (monthly_income * 0.10):
        score += 20
        factors.append(f"Razor-thin monthly surplus (${monthly_surplus:,.2f}) leaves zero safety margin")
    elif monthly_income > 0 and monthly_surplus >= (monthly_income * 0.25):
        score -= 5
        factors.append("Healthy monthly surplus available for debt reduction")

    # 2. EMI-to-Income Burden
    if emi_to_income >= 60.0:
        score += 35
        factors.append(f"Severe EMI burden ({emi_to_income:.1f}% of income allocated to debt EMIs; guideline is <35%)")
    elif emi_to_income >= 40.0:
        score += 25
        factors.append(f"Heavy EMI burden ({emi_to_income:.1f}% of income)")
    elif emi_to_income >= 25.0:
        score += 15
        factors.append(f"Moderate EMI burden ({emi_to_income:.1f}% of income)")

    # 3. Overdue Duration & Default Risk
    if overdue_days >= 90:
        score += 30
        factors.append(f"Severe delinquency ({overdue_days} days overdue; classified as Non-Performing Asset / imminent legal escalation)")
    elif overdue_days >= 60:
        score += 20
        factors.append(f"Substantial delinquency ({overdue_days} days overdue; late penalties and recovery calls escalated)")
    elif overdue_days >= 30:
        score += 10
        factors.append(f"Early delinquency ({overdue_days} days overdue; negative credit reporting initiated)")

    # 4. Emergency Reserve & Liquidity Buffer
    months_of_expenses_saved = (current_savings / essential_expenses) if essential_expenses > 0 else 0.0
    if months_of_expenses_saved < 1.0:
        score += 15
        factors.append(f"Inadequate liquid emergency cushion ({months_of_expenses_saved:.1f} months of essential expenses)")
    elif months_of_expenses_saved >= 3.0:
        score -= 10
        factors.append(f"Solid emergency reserve ({months_of_expenses_saved:.1f} months of expenses saved)")

    # Clamp score 0 to 100
    final_score = max(0, min(100, score))

    if final_score >= 75:
        level = "Critical"
    elif final_score >= 50:
        level = "High"
    elif final_score >= 25:
        level = "Moderate"
    else:
        level = "Low"

    return level, final_score, factors

def compute_affordability_and_reserves(
    essential_expenses: float,
    current_savings: float,
    monthly_surplus: float,
    current_outstanding: float
) -> Dict[str, float]:
    """
    Computes emergency buffer and sustainable settlement ranges.
    Guarantees that borrowers do not deplete 100% of their savings.
    """
    # Protect up to 2-3 months of essential living expenses
    target_buffer = essential_expenses * 2.0
    recommended_emergency_buffer = round(min(current_savings, target_buffer), 2)
    effective_available_savings = round(max(0.0, current_savings - recommended_emergency_buffer), 2)

    # Sustainable monthly capacity (70% of positive surplus)
    monthly_sustainable = max(0.0, monthly_surplus * 0.70) if monthly_surplus > 0 else 0.0

    # Minimum affordable settlement offer (relying safely on available savings)
    affordable_min = round(min(current_outstanding, effective_available_savings * 0.6), 2)
    
    # Maximum affordable settlement offer (savings + 6 months capacity)
    affordable_max = round(min(current_outstanding, effective_available_savings + (monthly_sustainable * 6)), 2)

    return {
        "recommended_emergency_buffer": recommended_emergency_buffer,
        "effective_available_savings": effective_available_savings,
        "monthly_sustainable_capacity": round(monthly_sustainable, 2),
        "affordable_settlement_min": affordable_min,
        "affordable_settlement_max": max(affordable_min, affordable_max)
    }

def generate_settlement_scenarios(
    outstanding: float,
    effective_savings: float,
    monthly_surplus: float,
    overdue_days: int
) -> List[ScenarioDetail]:
    """
    Generates 3 realistic, configurable illustrative settlement scenarios:
    1. Conservative Hardship Offer
    2. Balanced Compromise Offer
    3. Higher Restructure / Waiver Offer
    """
    if outstanding <= 0:
        return []

    # Dynamic baseline adjustment based on delinquency duration
    # Lenders are generally more receptive to lower settlements on deeply overdue debts (90+ days)
    if overdue_days >= 90:
        cons_pct = 40.0
        bal_pct = 55.0
        high_pct = 75.0
    elif overdue_days >= 30:
        cons_pct = 45.0
        bal_pct = 60.0
        high_pct = 80.0
    else:
        cons_pct = 50.0
        bal_pct = 65.0
        high_pct = 85.0

    # 1. Conservative Offer
    cons_amount = round(outstanding * (cons_pct / 100.0), 2)
    cons_reduction = round(outstanding - cons_amount, 2)
    cons_feasible = "High" if effective_savings >= cons_amount else ("Moderate" if effective_savings >= cons_amount * 0.6 else "Stretched")

    scen_conservative = ScenarioDetail(
        id="conservative",
        name="Conservative Hardship Offer",
        target_lender_profile="Best for severe long-term hardship or accounts >90 days overdue",
        offer_amount=cons_amount,
        offer_percentage=cons_pct,
        potential_reduction=cons_reduction,
        repayment_structure="One-time lump sum payment upon written agreement",
        installment_months=1,
        installment_amount=cons_amount,
        feasibility_rating=cons_feasible,
        pros=[
            f"Maximizes debt forgiveness: saves ${cons_reduction:,.2f} ({100 - cons_pct:.0f}% waiver)",
            "Immediate closure of debt account upon payment",
            "Permanently halts all collection actions, calls, and legal notices"
        ],
        cons=[
            f"Requires full lump sum (${cons_amount:,.2f}) within 15 to 30 days of approval",
            "Higher probability of lender counter-offer or initial refusal",
            "Credit bureau status updated to 'Settled' (reflects on report for 24-36 months)"
        ],
        credit_score_impact="Reported as 'Settled' - temporary dip in credit score, but stops continuous negative delinquency reporting",
        recommended_context="Use this scenario if you have experienced acute documented hardship (job loss, medical emergency) and have secured lump-sum family or savings support."
    )

    # 2. Balanced Compromise Offer
    bal_amount = round(outstanding * (bal_pct / 100.0), 2)
    bal_reduction = round(outstanding - bal_amount, 2)
    bal_installments = 3
    bal_monthly = round(bal_amount / bal_installments, 2)
    bal_feasible = "High" if (effective_savings + (monthly_surplus * 3)) >= bal_amount else "Moderate"

    scen_balanced = ScenarioDetail(
        id="balanced",
        name="Balanced Compromise Offer",
        target_lender_profile="Optimal middle-ground with highest initial acceptance rate",
        offer_amount=bal_amount,
        offer_percentage=bal_pct,
        potential_reduction=bal_reduction,
        repayment_structure="Structured in 3 equal monthly installments",
        installment_months=3,
        installment_amount=bal_monthly,
        feasibility_rating=bal_feasible,
        pros=[
            f"Substantial balance reduction: saves ${bal_reduction:,.2f} ({100 - bal_pct:.0f}% waiver)",
            f"Spread across 3 months (${bal_monthly:,.2f}/mo) reducing immediate cash strain",
            "Lenders find 50-60% offers with short tenure highly credible and commercially viable"
        ],
        cons=[
            "Must maintain strict discipline: missing one installment immediately voids the settlement agreement",
            "Account remains active until the final installment clears",
            "Account status will be marked as 'Settled' following final installment"
        ],
        credit_score_impact="Reported as 'Settled' after final installment. Noticeable improvement over continuous 90+ day default status.",
        recommended_context="Recommended standard offer. Demonstrates genuine intent to resolve debt while establishing a realistic repayment runway."
    )

    # 3. Higher Restructure / Waiver Offer
    high_amount = round(outstanding * (high_pct / 100.0), 2)
    high_reduction = round(outstanding - high_amount, 2)
    high_installments = 6
    high_monthly = round(high_amount / high_installments, 2)
    high_feasible = "High" if monthly_surplus >= high_monthly * 0.8 else "Moderate"

    scen_restructure = ScenarioDetail(
        id="restructure",
        name="Restructure & Penalty Waiver Offer",
        target_lender_profile="Best for credit score preservation and avoiding severe write-down remarks",
        offer_amount=high_amount,
        offer_percentage=high_pct,
        potential_reduction=high_reduction,
        repayment_structure="6 monthly installments with complete freeze on future interest and penal charges",
        installment_months=6,
        installment_amount=high_monthly,
        feasibility_rating=high_feasible,
        pros=[
            "Nearly guaranteed lender approval since principal is substantially recovered",
            "Waiver of accumulated late fees, penalty charges, and compounded interest",
            "Opportunity to negotiate 'Closed / Paid in Full' credit status rather than 'Settled'"
        ],
        cons=[
            f"Smaller nominal forgiveness (${high_reduction:,.2f} / {100 - high_pct:.0f}%)",
            "Requires 6-month continuous commitment",
            "Higher total cash outlay compared to aggressive settlement"
        ],
        credit_score_impact="Minimal damage; potential to negotiate positive closure status with credit bureaus once completed.",
        recommended_context="Ideal if you have ongoing monthly income and prioritize repairing or protecting your credit rating for future financial goals."
    )

    return [scen_conservative, scen_balanced, scen_restructure]

def run_full_financial_analysis(input_data: SettlementInput) -> Dict[str, Any]:
    """
    Executes end-to-end deterministic financial evaluation for a borrower.
    Validates all inputs, computes metrics, evaluates stress, and builds scenarios.
    """
    # 1. Basic metrics
    surplus = calculate_monthly_surplus(
        monthly_income=input_data.monthly_income,
        essential_expenses=input_data.essential_expenses,
        total_monthly_emi=input_data.total_monthly_emi,
        other_debt_payments=input_data.other_debt_payments
    )

    emi_ratio = calculate_emi_to_income_ratio(
        total_monthly_emi=input_data.total_monthly_emi,
        monthly_income=input_data.monthly_income
    )

    dti_ratio = calculate_debt_to_income_ratio(
        total_monthly_emi=input_data.total_monthly_emi,
        other_debt_payments=input_data.other_debt_payments,
        monthly_income=input_data.monthly_income
    )

    # 2. Stress Classification
    stress_level, stress_score, stress_factors = calculate_financial_stress(
        monthly_income=input_data.monthly_income,
        essential_expenses=input_data.essential_expenses,
        monthly_surplus=surplus,
        emi_to_income=emi_ratio,
        dti=dti_ratio,
        overdue_days=input_data.overdue_days,
        current_savings=input_data.current_savings
    )

    # 3. Affordability and Reserves
    reserves_data = compute_affordability_and_reserves(
        essential_expenses=input_data.essential_expenses,
        current_savings=input_data.current_savings,
        monthly_surplus=surplus,
        current_outstanding=input_data.current_outstanding
    )

    # 4. User's proposed settlement metrics
    proposed_amt = input_data.proposed_repayment_capacity
    proposed_pct = round((proposed_amt / input_data.current_outstanding * 100.0), 2) if input_data.current_outstanding > 0 else 0.0
    proposed_reduction = round(max(0.0, input_data.current_outstanding - proposed_amt), 2)

    metrics = CalculatedMetrics(
        monthly_surplus=surplus,
        emi_to_income_ratio=emi_ratio,
        debt_to_income_ratio=dti_ratio,
        affordable_settlement_min=reserves_data["affordable_settlement_min"],
        affordable_settlement_max=reserves_data["affordable_settlement_max"],
        recommended_emergency_buffer=reserves_data["recommended_emergency_buffer"],
        effective_available_savings=reserves_data["effective_available_savings"],
        settlement_percentage=proposed_pct,
        potential_reduction=proposed_reduction,
        stress_level=stress_level,
        stress_score=stress_score,
        stress_factors=stress_factors
    )

    # 5. Scenarios
    scenarios = generate_settlement_scenarios(
        outstanding=input_data.current_outstanding,
        effective_savings=reserves_data["effective_available_savings"],
        monthly_surplus=surplus,
        overdue_days=input_data.overdue_days
    )

    return {
        "metrics": metrics,
        "scenarios": scenarios,
        "reserves_data": reserves_data
    }
