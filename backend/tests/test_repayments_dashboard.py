def test_repayments_and_dashboard_workflow(client):
    reg = client.post("/api/auth/register", json={
        "email": "dashboard_user@example.com",
        "password": "Password123!",
        "full_name": "Benjamin Franklin",
        "monthly_income": 6000.0,
        "essential_expenses": 3200.0,
        "current_savings": 10000.0
    })
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create two loans
    l1 = client.post("/api/loans", json={
        "lender_name": "Bank of America",
        "loan_type": "Auto Loan",
        "account_reference": "BOA-112233",
        "original_amount": 20000.0,
        "outstanding_balance": 15000.0,
        "monthly_emi": 500.0,
        "overdue_days": 0
    }, headers=headers).json()

    l2 = client.post("/api/loans", json={
        "lender_name": "Discover Card",
        "loan_type": "Credit Card",
        "account_reference": "DISC-9988",
        "original_amount": 8000.0,
        "outstanding_balance": 7000.0,
        "monthly_emi": 250.0,
        "overdue_days": 35,
        "status": "Overdue"
    }, headers=headers).json()

    # Verify Dashboard summary initially
    dash_sum = client.get("/api/dashboard/summary", headers=headers).json()
    assert dash_sum["total_debt"] == 22000.0
    assert dash_sum["total_monthly_emi"] == 750.0
    assert dash_sum["active_loans_count"] == 2
    assert dash_sum["overdue_loans_count"] == 1
    assert dash_sum["monthly_surplus"] == 2050.0 # 6000 - 3200 - 750

    # Record a settlement payment on loan 2
    repay_res = client.post("/api/repayments", json={
        "loan_id": l2["id"],
        "payment_type": "Settlement Lump Sum",
        "amount_paid": 4000.0,
        "payment_date": "2026-10-18",
        "notes": "Agreed 50% settlement"
    }, headers=headers)
    assert repay_res.status_code == 201
    assert repay_res.json()["remaining_balance_after"] == 3000.0

    # Loan 2 status should now be Settled and EMI reduced
    l2_updated = client.get(f"/api/loans/{l2['id']}", headers=headers).json()
    assert l2_updated["status"] == "Settled"
    assert l2_updated["monthly_emi"] == 0.0

    # Check Dashboard charts
    charts = client.get("/api/dashboard/charts", headers=headers).json()
    assert "debt_by_lender" in charts
    assert "emi_distribution" in charts
    assert "income_vs_obligations" in charts
    assert len(charts["recovery_timeline"]) == 1
