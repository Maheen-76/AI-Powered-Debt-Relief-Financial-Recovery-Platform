def test_loan_crud_and_user_isolation(client):
    # Register User A
    res_a = client.post("/api/auth/register", json={
        "email": "user_a@example.com",
        "password": "Password123!",
        "full_name": "User Alpha"
    })
    token_a = res_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # Register User B
    res_b = client.post("/api/auth/register", json={
        "email": "user_b@example.com",
        "password": "Password123!",
        "full_name": "User Beta"
    })
    token_b = res_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # 1. User A creates a loan
    loan_payload = {
        "lender_name": "Chase Bank",
        "loan_type": "Personal Loan",
        "account_reference": "CH-12345678",
        "original_amount": 25000.0,
        "outstanding_balance": 18500.0,
        "monthly_emi": 620.0,
        "interest_rate": 14.5,
        "overdue_days": 45,
        "missed_installments_amount": 1240.0,
        "status": "Overdue",
        "notes": "Medical hardship"
    }
    create_res = client.post("/api/loans", json=loan_payload, headers=headers_a)
    assert create_res.status_code == 201
    loan_a = create_res.json()
    loan_id = loan_a["id"]
    assert loan_a["masked_account_reference"] == "••••5678"
    assert loan_a["outstanding_balance"] == 18500.0

    # 2. User A retrieves loans
    list_res = client.get("/api/loans", headers=headers_a)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1

    # 3. User B cannot see User A's loan
    list_b_res = client.get("/api/loans", headers=headers_b)
    assert list_b_res.status_code == 200
    assert len(list_b_res.json()) == 0

    # 4. User B cannot access User A's loan by ID
    get_b = client.get(f"/api/loans/{loan_id}", headers=headers_b)
    assert get_b.status_code == 404

    # 5. User B cannot update User A's loan
    update_b = client.put(f"/api/loans/{loan_id}", json={"outstanding_balance": 1000.0}, headers=headers_b)
    assert update_b.status_code == 404

    # 6. User B cannot delete User A's loan
    del_b = client.delete(f"/api/loans/{loan_id}", headers=headers_b)
    assert del_b.status_code == 404

    # 7. User A updates the loan
    update_a = client.put(f"/api/loans/{loan_id}", json={
        "outstanding_balance": 17000.0,
        "overdue_days": 60
    }, headers=headers_a)
    assert update_a.status_code == 200
    assert update_a.json()["outstanding_balance"] == 17000.0
    assert update_a.json()["overdue_days"] == 60

    # 8. User A checks summary stats
    stats_res = client.get("/api/loans/summary/stats", headers=headers_a)
    assert stats_res.status_code == 200
    stats = stats_res.json()
    assert stats["total_outstanding"] == 17000.0
    assert stats["total_loans"] == 1
    assert stats["overdue_loans_count"] == 1

    # 9. User A deletes the loan
    del_a = client.delete(f"/api/loans/{loan_id}", headers=headers_a)
    assert del_a.status_code == 200
    assert client.get(f"/api/loans/{loan_id}", headers=headers_a).status_code == 404
