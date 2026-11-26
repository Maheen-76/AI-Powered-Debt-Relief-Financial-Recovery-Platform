def test_settlement_analysis_workflow(client):
    # Register user
    reg = client.post("/api/auth/register", json={
        "email": "advisor_user@example.com",
        "password": "Password123!",
        "full_name": "Marcus Aurelius"
    })
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create a loan first
    loan_res = client.post("/api/loans", json={
        "lender_name": "Wells Fargo",
        "loan_type": "Credit Card",
        "account_reference": "WF-44556677",
        "original_amount": 15000.0,
        "outstanding_balance": 12000.0,
        "monthly_emi": 400.0,
        "overdue_days": 70
    }, headers=headers)
    loan_id = loan_res.json()["id"]

    # Run analysis
    analysis_payload = {
        "loan_id": loan_id,
        "current_outstanding": 12000.0,
        "monthly_income": 3500.0,
        "essential_expenses": 2200.0,
        "total_monthly_emi": 400.0,
        "other_debt_payments": 100.0,
        "current_savings": 3000.0,
        "overdue_days": 70,
        "proposed_repayment_capacity": 5500.0,
        "borrower_hardship_reason": "Medical emergency and temporary job reduction"
    }

    res = client.post("/api/analysis/settlement", json=analysis_payload, headers=headers)
    assert res.status_code == 201
    data = res.json()
    assert "metrics" in data
    assert "scenarios" in data
    assert len(data["scenarios"]) == 3
    assert "guidance" in data
    analysis_id = data["id"]

    # Check history
    hist_res = client.get("/api/analysis/history", headers=headers)
    assert hist_res.status_code == 200
    assert len(hist_res.json()) >= 1
    assert hist_res.json()[0]["id"] == analysis_id

    # Check detail
    detail_res = client.get(f"/api/analysis/{analysis_id}", headers=headers)
    assert detail_res.status_code == 200
    assert detail_res.json()["metrics"]["monthly_surplus"] == 800.0

    # Delete
    del_res = client.delete(f"/api/analysis/{analysis_id}", headers=headers)
    assert del_res.status_code == 200
