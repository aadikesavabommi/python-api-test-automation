import pytest
from utils.data_loader import load_test_data


test_data = load_test_data("posts.json")


@pytest.mark.parametrize("case", test_data)
def test_get_posts_data_driven(api_client, case):

    post_id = case["post_id"]
    expected_status = case["expected_status"]

    response = api_client.get(f"/posts/{post_id}")

    assert response.status_code == expected_status

    if expected_status == 200:
        data = response.json()
        assert data["id"] == post_id
        assert "title" in data
        assert "body" in data