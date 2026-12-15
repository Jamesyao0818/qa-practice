"""API tests for JSONPlaceholder. Run with: pytest -v test_api.py"""
import os

import pytest
import requests

BASE_URL = os.environ.get("API_URL", "https://jsonplaceholder.typicode.com")
TIMEOUT = 10  # seconds: never let a test hang forever on a slow server


def test_get_existing_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.status_code == 200


def test_post_has_expected_fields():
    post = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT).json()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert set(post) == {"userId", "id", "title", "body"}


def test_response_is_json():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.headers["Content-Type"].startswith("application/json")


def test_missing_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=TIMEOUT)
    assert response.status_code == 404


def test_user_nested_fields():
    user = requests.get(f"{BASE_URL}/users/1", timeout=TIMEOUT).json()
    assert user["name"] == "Leanne Graham"
    assert user["email"] == "Sincere@april.biz"
    assert user["address"]["city"] == "Gwenborough"


@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),      # first post
    (100, 200),    # last post
    (101, 404),    # one past the end
    (0, 404),      # ids start at 1
])
def test_post_id_boundaries(post_id, expected_status):
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=TIMEOUT)
    assert response.status_code == expected_status


def test_create_post_returns_201_and_echoes_data():
    new_post = {"title": "hello", "body": "my first API test", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT)
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == "hello"
    assert "id" in created


@pytest.mark.xfail(reason="Known issue: JSONPlaceholder never saves new posts")
def test_created_post_can_be_read_back():
    new_post = {"title": "hello", "body": "my first API test", "userId": 1}
    created = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT).json()
    response = requests.get(f"{BASE_URL}/posts/{created['id']}", timeout=TIMEOUT)
    assert response.status_code == 200
