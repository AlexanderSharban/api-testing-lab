import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_posts():
    r = requests.get(BASE_URL + "/posts")
    assert r.status_code == 200
    assert "application/json" in r.headers["Content-Type"]


def test_get_post_by_id():
    r = requests.get(BASE_URL + "/posts/1")
    data = r.json()

    assert r.status_code == 200
    assert data["id"] == 1
    assert isinstance(data["userId"], int)
    assert data["title"] != ""


def test_create_post():
    payload = {
        "title": "Test",
        "body": "Automation test",
        "userId": 1
    }

    r = requests.post(BASE_URL + "/posts", json=payload)
    data = r.json()

    assert r.status_code == 201
    assert "id" in data


def test_not_found():
    r = requests.get(BASE_URL + "/posts/9999")
    assert r.status_code == 404