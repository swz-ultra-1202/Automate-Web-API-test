import requests
import json
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

# ---------------------------------------------------------------
# Helper function for clean & professional output
# ---------------------------------------------------------------
def output(title, response, limit=5):
    print("\n" + "="*80)
    print(f"{title}")
    print("-"*80)
    print(f"Status Code: {response.status_code}")
    
    try:
        data = response.json()
        if isinstance(data, list):
            data = data[:limit]  # Only show first 5 items
        print("Response JSON:")
        print(json.dumps(data, indent=4))
    except Exception:
        print("Raw Response:")
        print(response.text)
    
    print("="*80)


# ---------------------------------------------------------------
# 1. GET Test
# ---------------------------------------------------------------
def test_get_posts():
    response = requests.get(f"{BASE_URL}/posts")

    # Assertions
    assert response.status_code == 200
    assert isinstance(response.json(), list)

    output("GET /posts", response)


# ---------------------------------------------------------------
# 2. POST Test
# ---------------------------------------------------------------
def test_create_post():
    payload = {
        "title": "hello",
        "body": "test body",
        "userId": 1,
    }

    response = requests.post(f"{BASE_URL}/posts", json=payload)

    # Assertions
    assert response.status_code == 201
    assert response.json().get("title") == "hello"

    output("POST /posts", response)


# ---------------------------------------------------------------
# 3. PUT Test
# ---------------------------------------------------------------
def test_update_post():
    payload = {
        "title": "updated title",
        "body": "updated body",
        "userId": 1,
    }

    response = requests.put(f"{BASE_URL}/posts/1", json=payload)

    # Assertions
    assert response.status_code in [200, 201]
    assert response.json().get("title") == "updated title"

    output("PUT /posts/1", response)


# ---------------------------------------------------------------
# 4. DELETE Test
# ---------------------------------------------------------------
def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1")

    # Assertions
    assert response.status_code in [200, 204]

    output("DELETE /posts/1", response)


# ---------------------------------------------------------------
# Run all tests if script is run directly
# ---------------------------------------------------------------
if __name__ == "__main__":
    test_get_posts()
    test_create_post()
    test_update_post()
    test_delete_post()
