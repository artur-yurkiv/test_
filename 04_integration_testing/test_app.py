import json
import sqlite3
import pytest
from app import (
    create_app,
    export_tasks,
    init_db,
    load_tasks_from_json,
)


@pytest.fixture
def temp_env(tmp_path):
    db_file = tmp_path / "test_tasks.db"
    json_file = tmp_path / "tasks.json"
    app = create_app(db_path=db_file, export_path=json_file)
    client = app.test_client()
    return {
        "client": client,
        "db_path": db_file,
        "json_path": json_file,
    }


def test_export_tasks_empty_and_broken_json(tmp_path):
    db_path = tmp_path / "empty.db"
    json_path = tmp_path / "empty.json"

    exported = export_tasks(db_path, json_path)
    assert exported == []
    assert json.loads(json_path.read_text(encoding="utf-8")) == []
    assert load_tasks_from_json(json_path) == []

    broken_json = tmp_path / "broken.json"
    broken_json.write_text("{невалідний json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        load_tasks_from_json(broken_json)


def test_init_db_and_two_tasks_order(tmp_path):
    db_path = tmp_path / "ordered.db"
    init_db(db_path)

    with sqlite3.connect(db_path) as conn:
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Перше завдання",))
        conn.execute("INSERT INTO tasks (title) VALUES (?)", ("Друге завдання",))
        conn.commit()

        rows = conn.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()

    assert len(rows) == 2
    assert rows[0][1] == "Перше завдання"
    assert rows[1][1] == "Друге завдання"
    assert rows[0][0] < rows[1][0]


def test_create_and_list_tasks_integration(temp_env):
    client = temp_env["client"]
    db_path = temp_env["db_path"]
    json_path = temp_env["json_path"]

    res_post = client.post("/tasks", json={"title": "Вивчити pytest"})
    assert res_post.status_code == 201
    created = res_post.get_json()
    assert created["title"] == "Вивчити pytest"
    assert isinstance(created["id"], int)

    with sqlite3.connect(db_path) as conn:
        db_rows = conn.execute("SELECT id, title FROM tasks").fetchall()
    assert db_rows == [(created["id"], "Вивчити pytest")]

    exported_data = json.loads(json_path.read_text(encoding="utf-8"))
    assert exported_data == [created]

    res_get = client.get("/tasks")
    assert res_get.status_code == 200
    assert res_get.get_json() == {"tasks": [created]}


def test_create_task_missing_title_returns_400(temp_env):
    client = temp_env["client"]

    res_no_title = client.post("/tasks", json={})
    assert res_no_title.status_code == 400
    assert "error" in res_no_title.get_json()

    res_empty_title = client.post("/tasks", json={"title": "   "})
    assert res_empty_title.status_code == 400


def test_delete_task_removes_from_db_and_json(temp_env):
    client = temp_env["client"]
    db_path = temp_env["db_path"]
    json_path = temp_env["json_path"]

    t1 = client.post("/tasks", json={"title": "Завдання 1"}).get_json()
    t2 = client.post("/tasks", json={"title": "Завдання 2"}).get_json()

    res_del = client.delete(f"/tasks/{t1['id']}")
    assert res_del.status_code == 200
    assert res_del.get_json() == {"deleted_id": t1["id"]}

    with sqlite3.connect(db_path) as conn:
        remaining = conn.execute("SELECT id, title FROM tasks").fetchall()
    assert remaining == [(t2["id"], "Завдання 2")]

    exported_after_delete = json.loads(json_path.read_text(encoding="utf-8"))
    assert exported_after_delete == [t2]

    res_not_found = client.delete(f"/tasks/{t1['id']}")
    assert res_not_found.status_code == 404