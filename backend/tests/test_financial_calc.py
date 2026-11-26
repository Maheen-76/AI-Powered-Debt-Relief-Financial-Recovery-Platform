from app.services.financial_calc import (
    calculate_monthly_surplus,
    calculate_emi_to_income_ratio,
    calculate_debt_to_income_ratio,
    calculate_financial_stress,
    compute_affordability_and_reserves,
    generate_settlement_scenarios,
    run_full_financial_analysis
)
from app.schemas.analysis import SettlementInput

def test_financial_calculations():
    # Surplus
    surplus = calculate_monthly_surplus(income:=4000.0, expenses:=2200.0, emi:=600.0, other:=200.0)
    assert surplus == 1000.0

    # Negative surplus
    neg_surplus = calculate_monthly_surplus(2000.0, 2500.0, 500.0, 0.0)
    assert neg_surplus == -1000.0

    # Ratios
    emi_ratio = calculate_emi_to_income_ratio(600.0, 4000.0)
    assert emi_ratio == 15.0

    # Zero income division-by-zero protection
    zero_emi_ratio = calculate_emi_to_income_ratio(500.0, 0.0)
    assert zero_emi_ratio == 100.0

    dti = calculate_debt_to_income_ratio(600.0, 200.0, 4000.0)
    assert dti == 20.0

def test_stress_classification():
    # Severe stress scenario: negative surplus, >90 days overdue, high EMI
    level, score, factors = calculate_financial_stress(
        monthly_income=2000.0,
        essential_expenses=2200.0,
        monthly_surplus=-1000.0,
        emi_to_income=65.0,
        dti=70.0,
        overdue_days=95,
        current_savings=500.0
    )
    assert level == "Critical"
    assert score >= 75
    assert len(factors) >= 3

    # Low stress scenario
    low_level, low_score, low_factors = calculate_financial_stress(
        monthly_income=8000.0,
        essential_expenses=3000.0,
        monthly_surplus=3500.0,
        emi_to_income=15.0,
        dti=18.0,
        overdue_days=0,
        current_savings=25000.0
    )
    assert low_level == "Low"
    assert low_score <= 25

def test_affordability_and_scenarios():
    reserves = compute_affordability_and_reserves(
        essential_expenses=2000.0,
        current_savings=5000.0,
        monthly_surplus=500.0,
        current_outstanding=40000.0
    )
    # Does not assume all savings are available (preserves buffer)
    assert reserves["recommended_emergency_buffer"] == 4000.0 # 2 months expenses
    assert reserves["effective_available_savings"] == 1000.0

    scenarios = generate_settlement_scenarios(
        outstanding=40000.0,
        effective_savings=1000.0,
        monthly_surplus=500.0,
        overdue_days=95
    )
    assert len(scenarios) == 3
    ids = [s.id for s in scenarios]
    assert "conservative" in ids
    assert "balanced" in ids
    assert "restructure" in ids
    # Sum of offer + reduction must equal outstanding
    for s in scenarios:
        assert round(s.offer_amount + s.potential_reduction, 2) == 40000.0
