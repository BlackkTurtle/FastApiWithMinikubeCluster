import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal, init_db

@pytest.fixture
def client():
    init_db()
    return TestClient(app)

def test_create_user(client):
    response = client.post("/users/", json={"username": "testuser", "email": "test@example.com"})
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_get_user(client):
    client.post("/users/", json={"username": "testuser2", "email": "test2@example.com"})
    response = client.get("/users/1")
    assert response.status_code == 200

def test_create_post(client):
    client.post("/users/", json={"username": "testuser3", "email": "test3@example.com"})
    response = client.post("/posts/", json={"title": "Test", "content": "Content", "user_id": 1})
    assert response.status_code == 200