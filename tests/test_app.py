import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app().test_client()
def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}
def test_starts_empty(client):
    assert client.get("/api/todos").get_json() == []
def test_add_todo(client):
    res = client.post("/api/todos", json={"title": "Buy milk"})
    assert res.status_code == 201
    assert res.get_json() == {"id": 1, "title": "Buy milk", "done": False}
def test_title_required(client):
    assert client.post("/api/todos", json={"title": "  "}).status_code == 400
def test_toggle_todo(client):
    client.post("/api/todos", json={"title": "Walk dog"})
    assert client.patch("/api/todos/1").get_json()["done"] is True
def test_delete_todo(client):
    client.post("/api/todos", json={"title": "Pay bills"})
    assert client.delete("/api/todos/1").status_code == 204
    assert client.get("/api/todos").get_json() == []
def test_missing_todo_returns_404(client):
    assert client.delete("/api/todos/99").status_code == 404