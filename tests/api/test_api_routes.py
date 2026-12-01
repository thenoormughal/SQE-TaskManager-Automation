
import pytest

from app import create_app


pytestmark = pytest.mark.api


# Reusable Flask API client fixture
@pytest.fixture
def client(test_db):
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


# Reusable task creation fixture
@pytest.fixture
def sample_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Sample SQE Task",
            "completed": False
        }
    )

    assert response.status_code == 201
    return response.get_json()


# API01 - Retrieve empty task list
def test_get_empty_task_list(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


# API02 - Retrieve existing task
def test_get_existing_task(client, sample_task):
    task_id = sample_task["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.get_json()["id"] == task_id
    assert response.get_json()["title"] == "Sample SQE Task"


# API03 - Retrieve nonexistent task
def test_get_nonexistent_task(client):
    response = client.get("/tasks/99999")

    assert response.status_code == 404


# API04 - Create valid task
def test_create_valid_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Prepare Final Viva",
            "deadline": "2026-12-05",
            "completed": False
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["id"] is not None
    assert data["title"] == "Prepare Final Viva"
    assert data["deadline"] == "2026-12-05"
    assert data["completed"] is False


# API05 - Create task without required title
def test_create_task_without_title(client):
    response = client.post(
        "/tasks",
        json={"completed": False}
    )

    assert response.status_code == 400


# API06 - Create task with invalid deadline
def test_create_task_invalid_deadline(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Invalid Deadline Task",
            "deadline": "2026-02-30"
        }
    )

    assert response.status_code == 400


# API07 - Update existing task
def test_update_existing_task(client, sample_task):
    task_id = sample_task["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated SQE Task",
            "completed": True
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["title"] == "Updated SQE Task"
    assert data["completed"] is True


# API08 - Update nonexistent task
def test_update_nonexistent_task(client):
    response = client.put(
        "/tasks/99999",
        json={"title": "Missing Task"}
    )

    assert response.status_code == 404


# API09 - Update task deadline
def test_update_task_deadline(client, sample_task):
    task_id = sample_task["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"deadline": "2026-12-10"}
    )

    assert response.status_code == 200
    assert response.get_json()["deadline"] == "2026-12-10"


# API10 - Update task with invalid deadline
def test_update_invalid_deadline(client, sample_task):
    task_id = sample_task["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={"deadline": "invalid-date"}
    )

    assert response.status_code == 400


# API11 - Delete existing task
def test_delete_existing_task(client, sample_task):
    task_id = sample_task["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204

    verification = client.get(f"/tasks/{task_id}")

    assert verification.status_code == 404


# API12 - Delete nonexistent task
def test_delete_nonexistent_task(client):
    response = client.delete("/tasks/99999")

    assert response.status_code == 404
