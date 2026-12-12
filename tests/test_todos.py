import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402

client = TestClient(app)


def test_crud_flow():
    created = client.post("/todos/", json={"title": "Write README", "description": "for todo-api"})
    assert created.status_code == 200
    todo_id = created.json()["id"]

    assert client.get(f"/todos/{todo_id}").json()["title"] == "Write README"

    updated = client.put(
        f"/todos/{todo_id}",
        json={"title": "Write README", "description": "done", "completed": True},
    )
    assert updated.status_code == 200
    assert updated.json()["completed"] is True

    assert client.delete(f"/todos/{todo_id}").status_code == 204
    assert client.get(f"/todos/{todo_id}").status_code == 404
