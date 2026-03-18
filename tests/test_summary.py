def test_get_user_summary(client):
    user_response = client.post(
        "/users/",
        json={
            "username": "bogdan",
            "email": "bogdan@example.com"
        }
    )
    user_id = user_response.json()["id"]

    food_response = client.post("/categories/", json={"name": "Food"})
    transport_response = client.post("/categories/", json={"name": "Transport"})

    food_id = food_response.json()["id"]
    transport_id = transport_response.json()["id"]

    client.post(
        "/transactions/",
        json={
            "amount": 450.50,
            "description": "Lunch",
            "user_id": user_id,
            "category_id": food_id
        }
    )

    client.post(
        "/transactions/",
        json={
            "amount": 150.00,
            "description": "Bus card",
            "user_id": user_id,
            "category_id": transport_id
        }
    )

    client.post(
        "/transactions/",
        json={
            "amount": 49.50,
            "description": "Coffee",
            "user_id": user_id,
            "category_id": food_id
        }
    )

    response = client.get(f"/transactions/summary/{user_id}")

    assert response.status_code == 200
    data = response.json()

    assert data["user_id"] == user_id
    assert data["total_transactions"] == 3
    assert float(data["total_amount"]) == 650.00

    categories = {item["category"]: float(item["total_amount"]) for item in data["by_category"]}
    assert categories["Food"] == 500.00
    assert categories["Transport"] == 150.00


def test_get_user_summary_user_not_found(client):
    response = client.get("/transactions/summary/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"