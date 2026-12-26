# Tests for the task API
import pytest
from fastapi.testclient import TestClient

import tasks

client = TestClient(tasks.app)


@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    monkeypatch.setattr(tasks, "DATABASE", tmp_path / "test.db")


def test_starts_empty():
    assert client.get("/tasks").json() == []


def test_create_and_list():
    response = client.post("/tasks", json={"title": "Buy bread"})
    assert response.status_code == 201
    task = {"id": 1, "title": "Buy bread", "done": False}
    assert client.get("/tasks").json() == [task]


def test_mark_done():
    client.post("/tasks", json={"title": "Study Python"})
    response = client.put("/tasks/1/done")
    assert response.json() == {"id": 1, "done": True}
    assert client.get("/tasks").json()[0]["done"] is True


def test_task_that_does_not_exist():
    response = client.put("/tasks/99/done")
    assert response.status_code == 404


def test_title_is_required():
    response = client.post("/tasks", json={})
    assert response.status_code == 422
