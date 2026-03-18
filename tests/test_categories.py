def test_create_category(client):
    response = client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Food"
    assert "id" in data


def test_create_category_duplicate(client):
    client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )

    response = client.post(
        "/categories/",
        json={
            "name": "Food"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Category already exists"


def test_get_categories(client):
    client.post("/categories/", json={"name": "Food"})
    client.post("/categories/", json={"name": "Transport"})

    response = client.get("/categories/")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] == "Food"
    assert data[1]["name"] == "Transport"