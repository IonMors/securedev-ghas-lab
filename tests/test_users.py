
from fastapi.testclient import TestClient

from app.main import app
from app.database import initialize_database

client = TestClient(app)


def setup_function():
    initialize_database()


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_secure_search_returns_matching_user():
    response = client.get("/users/search", params={"name": "Alice"})

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Alice"


def test_vulnerable_search_returns_matching_user():
    response = client.get(
        "/users/search-vulnerable",
        params={"name": "Alice"},
    )

    assert response.status_code == 200
    assert response.json()[0]["name"] == "Alice"


def test_secure_search_does_not_return_all_users_for_injection_input():
    response = client.get(
        "/users/search",
        params={"name": "' OR 1=1 --"},
    )

    assert response.status_code == 200
    assert response.json() == []
