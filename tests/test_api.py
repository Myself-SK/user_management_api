def test_root_redirects_to_docs(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/docs"


def test_list_users_and_pagination(client, user_payload):
    first = client.post("/users/", json=user_payload)
    second = client.post(
        "/users/",
        json={**user_payload, "email": "sam@example.com", "username": "sam"},
    )

    response = client.get("/users/?skip=1&limit=1")

    assert first.status_code == second.status_code == 200
    assert [user["email"] for user in response.json()] == ["sam@example.com"]


def test_get_user_by_id(client, user_payload):
    created = client.post("/users/", json=user_payload).json()

    response = client.get(f"/users/{created['id']}")

    assert response.status_code == 200
    assert response.json()["email"] == user_payload["email"]


def test_get_missing_user_by_id_returns_404(client):
    response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_get_user_by_email(client, user_payload):
    client.post("/users/", json=user_payload)

    response = client.get(f"/users/email/{user_payload['email']}")

    assert response.status_code == 200
    assert response.json()["username"] == user_payload["username"]


def test_get_missing_user_by_email_returns_404(client):
    response = client.get("/users/email/missing@example.com")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user(client, user_payload):
    response = client.post("/users/", json=user_payload)

    assert response.status_code == 200
    assert response.json()["email"] == user_payload["email"]
    assert "password" not in response.json()


def test_create_user_with_registered_email_returns_400(client, user_payload):
    client.post("/users/", json=user_payload)

    response = client.post(
        "/users/",
        json={**user_payload, "username": "another-username"},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"


def test_update_user(client, user_payload):
    client.post("/users/", json=user_payload)
    updated_payload = {**user_payload, "first_name": "Updated"}

    response = client.put("/users/", json=updated_payload)

    assert response.status_code == 200
    assert response.json()["first_name"] == "Updated"


def test_update_missing_user_returns_400(client, user_payload):
    response = client.put("/users/", json=user_payload)

    assert response.status_code == 400
    assert response.json()["detail"] == "User not Found"


def test_delete_user(client, user_payload):
    created = client.post("/users/", json=user_payload).json()

    response = client.delete(f"/users/{created['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]
    assert client.get(f"/users/{created['id']}").status_code == 404


def test_delete_missing_user_returns_404(client):
    response = client.delete("/users/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"
