def test_register_and_login(client):
    # 1. Register
    reg_payload = {
        "email": "testborrower@example.com",
        "password": "Password123!",
        "full_name": "Jane Doe",
        "monthly_income": 5000.0,
        "essential_expenses": 2800.0,
        "current_savings": 4000.0
    }
    res = client.post("/api/auth/register", json=reg_payload)
    assert res.status_code == 201
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "testborrower@example.com"
    token = data["access_token"]

    # 2. Duplicate registration fails
    dup_res = client.post("/api/auth/register", json=reg_payload)
    assert dup_res.status_code == 400

    # 3. Login with correct password
    login_res = client.post("/api/auth/login", json={
        "email": "testborrower@example.com",
        "password": "Password123!"
    })
    assert login_res.status_code == 200
    assert "access_token" in login_res.json()

    # 4. Login with invalid password fails
    bad_login = client.post("/api/auth/login", json={
        "email": "testborrower@example.com",
        "password": "WrongPassword!"
    })
    assert bad_login.status_code == 401

    # 5. Access /api/auth/me
    headers = {"Authorization": f"Bearer {token}"}
    me_res = client.get("/api/auth/me", headers=headers)
    assert me_res.status_code == 200
    assert me_res.json()["full_name"] == "Jane Doe"
    assert me_res.json()["monthly_income"] == 5000.0

    # 6. Update Profile
    update_res = client.put("/api/auth/profile", json={
        "full_name": "Jane Smith",
        "monthly_income": 5500.0
    }, headers=headers)
    assert update_res.status_code == 200
    assert update_res.json()["full_name"] == "Jane Smith"
    assert update_res.json()["monthly_income"] == 5500.0

    # 7. Change Password
    pw_res = client.post("/api/auth/change-password", json={
        "current_password": "Password123!",
        "new_password": "NewSecretPassword456!"
    }, headers=headers)
    assert pw_res.status_code == 200

    # 8. Login with new password
    new_login = client.post("/api/auth/login", json={
        "email": "testborrower@example.com",
        "password": "NewSecretPassword456!"
    })
    assert new_login.status_code == 200
