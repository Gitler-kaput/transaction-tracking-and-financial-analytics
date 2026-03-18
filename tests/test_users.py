def test_create_user(client):
    response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )

    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "bogdan"
    assert data["email"] == "bogdan@example.com"
    assert "id" in data


def test_create_user_duplicate_email(client):
    client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )

    response = client.post(
        "/users/",
        json={
            "username": "bogdan2",
            "email": "bogdan@example.com"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"


def test_create_user_duplicate_username(client):
    client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )

    response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan2@example.com"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Username already taken"


def test_get_users(client):
    client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )

    client.post(
        "/users/",
        json={
            "username": "alex",
            "email": "alex@example.com"
        }
    )

    response = client.get("/users/")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["username"] == "bogdan"
    assert data[1]["username"] == "alex"