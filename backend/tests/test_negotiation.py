def test_negotiation_letter_workflow(client):
    reg = client.post("/api/auth/register", json={
        "email": "negotiator@example.com",
        "password": "Password123!",
        "full_name": "Alexander Hamilton"
    })
    token = reg.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 1. Generate negotiation letter
    gen_payload = {
        "lender_name": "Citibank",
        "loan_type": "Personal Loan",
        "account_reference": "CITI-883399",
        "outstanding_balance": 18000.0,
        "overdue_days": 60,
        "monthly_income": 3000.0,
        "essential_expenses": 2000.0,
        "affordable_monthly_payment": 250.0,
        "proposed_lump_sum": 9000.0,
        "document_type": "Settlement request letter",
        "tone": "Formal",
        "hardship_reason": "Prolonged family illness and unexpected loss of secondary contract"
    }

    res = client.post("/api/negotiation/generate", json=gen_payload, headers=headers)
    assert res.status_code == 201
    doc = res.json()
    assert doc["document_type"] == "Settlement request letter"
    assert "Citibank" in doc["content"]
    assert "CITI-883399" in doc["subject"]
    doc_id = doc["id"]
    assert doc["version"] == 1

    # 2. Check history
    hist = client.get("/api/negotiation/history", headers=headers)
    assert hist.status_code == 200
    assert len(hist.json()) >= 1

    # 3. Update document (manual edit)
    updated_content = doc["content"] + "\n\nNote: Additional medical receipts attached."
    update_res = client.put(f"/api/negotiation/{doc_id}", json={
        "subject": doc["subject"],
        "content": updated_content,
        "change_summary": "Added medical receipts disclosure"
    }, headers=headers)
    assert update_res.status_code == 200
    updated_doc = update_res.json()
    assert updated_doc["version"] == 2
    assert "medical receipts" in updated_doc["content"]

    # 4. Retrieve detail with versions
    detail = client.get(f"/api/negotiation/{doc_id}", headers=headers)
    assert detail.status_code == 200
    assert len(detail.json()["versions"]) == 2

    # 5. Delete document
    del_res = client.delete(f"/api/negotiation/{doc_id}", headers=headers)
    assert del_res.status_code == 200
