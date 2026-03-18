def test_create_transaction(client):
    user_response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )
    user_id = user_response.json()["id"]

    category_response = client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )
    category_id = category_response.json()["id"]

    response = client.post(
        "/transactions/",
        json={
            "amount": 450.50,
            "description": "Lunch at cafe",
            "user_id": user_id,
            "category_id": category_id
        }
    )

    assert response.status_code == 201
    data = response.json()
    assert data["description"] == "Lunch at cafe"
    assert float(data["amount"]) == 450.50
    assert data["user_id"] == user_id
    assert data["category_id"] == category_id


def test_create_transaction_user_not_found(client):
    category_response = client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )
    category_id = category_response.json()["id"]

    response = client.post(
        "/transactions/",
        json={
            "amount": 300.00,
            "description": "Dinner",
            "user_id": 999,
            "category_id": category_id
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_transaction_category_not_found(client):
    user_response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )
    user_id = user_response.json()["id"]

    response = client.post(
        "/transactions/",
        json={
            "amount": 300.00,
            "description": "Dinner",
            "user_id": user_id,
            "category_id": 999
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found"


def test_get_transactions(client):
    user_response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )
    user_id = user_response.json()["id"]

    category_response = client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )
    category_id = category_response.json()["id"]

    client.post(
        "/transactions/",
        json={
            "amount": 450.50,
            "description": "Lunch at cafe",
            "user_id": user_id,
            "category_id": category_id
        }
    )

    client.post(
        "/transactions/",
        json={
            "amount": 200.00,
            "description": "Coffee",
            "user_id": user_id,
            "category_id": category_id
        }
    )

    response = client.get("/transactions/")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2