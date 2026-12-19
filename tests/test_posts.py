# Test 1: Retrieve a post
def test_get_post(api_client):
    response = api_client.get("/posts/1")

    assert response.status_code == 200

    data = response.json()

    assert data["userId"] == 1
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


# Test 2: Create a new post
def test_create_post(api_client):
    payload = {
        "title": "SDET Automation",
        "body": "My first API automation project",
        "userId": 1
    }

    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data


# Test 3: Replace an existing post
def test_update_post(api_client):
    payload = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Content",
        "userId": 1
    }

    response = api_client.put("/posts/1", payload)

    assert response.status_code == 200
    assert response.json()["title"] == payload["title"]
    assert response.json()["body"] == payload["body"]


# Test 4: Partially update a post
def test_patch_post(api_client):
    payload = {
        "title": "Partially Updated Title"
    }

    response = api_client.patch("/posts/1", payload)

    assert response.status_code == 200
    assert response.json()["title"] == payload["title"]


# Test 5: Delete a post
def test_delete_post(api_client):
    response = api_client.delete("/posts/1")

    assert response.status_code == 200


# Test 6: Retrieve a nonexistent post
def test_invalid_post(api_client):
    response = api_client.get("/posts/99999")

    assert response.status_code == 404