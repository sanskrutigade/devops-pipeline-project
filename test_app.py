import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        # Reset todos for each test
        from app import todos
        todos.clear()
        yield client


# ── Home Route ────────────────────────────────────────────────────────────────

def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_returns_json(client):
    response = client.get("/")
    assert response.content_type == "application/json"


def test_health_status_code(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_healthy(client):
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "healthy"


def test_info_status_code(client):
    response = client.get("/info")
    assert response.status_code == 200


# ── To-Do CRUD Routes ─────────────────────────────────────────────────────────

def test_create_todo(client):
    response = client.post("/todos", json={
        "title": "Build DevOps pipeline",
        "description": "Complete the project"
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Build DevOps pipeline"
    assert data["completed"] is False


def test_create_todo_missing_title(client):
    response = client.post("/todos", json={
        "description": "No title provided"
    })
    assert response.status_code == 400


def test_get_all_todos(client):
    client.post("/todos", json={"title": "Todo 1"})
    client.post("/todos", json={"title": "Todo 2"})
    response = client.get("/todos")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2


def test_get_single_todo(client):
    create_response = client.post("/todos", json={"title": "Test Todo"})
    todo_id = create_response.get_json()["id"]

    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Test Todo"


def test_get_nonexistent_todo(client):
    response = client.get("/todos/999")
    assert response.status_code == 404


def test_update_todo(client):
    create_response = client.post("/todos", json={"title": "Original"})
    todo_id = create_response.get_json()["id"]

    response = client.put(f"/todos/{todo_id}", json={
        "title": "Updated",
        "completed": True
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Updated"
    assert data["completed"] is True


def test_delete_todo(client):
    create_response = client.post("/todos", json={"title": "To Delete"})
    todo_id = create_response.get_json()["id"]

    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 200

    get_response = client.get(f"/todos/{todo_id}")
    assert get_response.status_code == 404


def test_unknown_route_returns_404(client):
    response = client.get("/unknown-endpoint")
    assert response.status_code == 404
