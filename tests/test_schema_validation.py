import json
from pathlib import Path

from jsonschema import validate


schema_path = (
    Path(__file__).resolve().parent.parent
    / "schemas"
    / "post_schema.json"
)

with open(schema_path, "r", encoding="utf-8") as file:
    post_schema = json.load(file)


# Test 1: Validate a single post schema
def test_single_post_schema(api_client):

    response = api_client.get("/posts/1")

    assert response.status_code == 200

    validate(
        instance=response.json(),
        schema=post_schema
    )


# Test 2: Validate all posts
def test_all_posts_schema(api_client):

    response = api_client.get("/posts")

    assert response.status_code == 200

    posts = response.json()

    assert isinstance(posts, list)
    assert len(posts) == 100

    for post in posts:
        validate(
            instance=post,
            schema=post_schema
        )


# Test 3: Validate newly created post
def test_created_post_schema(api_client):

    payload = {
        "title": "Schema Validation",
        "body": "Testing API response structure",
        "userId": 1
    }

    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    validate(
        instance=response.json(),
        schema=post_schema
    )