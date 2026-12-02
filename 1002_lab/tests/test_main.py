import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Todo API v1.0.0"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_todo():
    response = client.post(
        "/todos",
        json={
            "title": "Test Task",
            "description": "Test description",
            "category": "test",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert "id" in data


def test_get_todos():
    client.post("/todos", json={"title": "Task 1"})
    response = client.get("/todos")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1


def test_get_todo_not_found():
    response = client.get("/todos/non-existent-id")
    assert response.status_code == 404


def test_get_categories():
    client.post("/todos", json={"title": "Cat task", "category": "work"})
    response = client.get("/categories")
    assert response.status_code == 200
    assert "work" in response.json()
