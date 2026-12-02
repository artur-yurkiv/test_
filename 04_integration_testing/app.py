import json
import sqlite3
from pathlib import Path
from typing import Any
from flask import Flask, jsonify, request


def init_db(db_path: str | Path) -> None:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
            """
        )
        conn.commit()


def get_all_tasks(db_path: str | Path) -> list[dict[str, Any]]:
    init_db(db_path)
    with sqlite3.connect(Path(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()
    return [{"id": row["id"], "title": row["title"]} for row in rows]


def export_tasks(db_path: str | Path, json_path: str | Path) -> list[dict[str, Any]]:
    tasks = get_all_tasks(db_path)
    out_file = Path(json_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return tasks


def load_tasks_from_json(json_path: str | Path) -> list[dict[str, Any]]:
    path = Path(json_path)
    if not path.exists():
        return []
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)
    if not isinstance(data, list):
        raise ValueError("Некоректний формат JSON-файлу завдань")
    return data


def create_app(db_path: str | Path, export_path: str | Path | None = None) -> Flask:
    app = Flask(__name__)
    app.config["DB_PATH"] = str(db_path)
    app.config["EXPORT_PATH"] = str(export_path) if export_path else None

    init_db(app.config["DB_PATH"])

    @app.get("/tasks")
    def list_tasks():
        tasks = get_all_tasks(app.config["DB_PATH"])
        return jsonify({"tasks": tasks}), 200

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Очікується JSON-об'єкт"}), 400

        title = payload.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Поле 'title' є обов'язковим"}), 400

        clean_title = title.strip()
        with sqlite3.connect(Path(app.config["DB_PATH"])) as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (title) VALUES (?)",
                (clean_title,),
            )
            conn.commit()
            task_id = cursor.lastrowid

        task = {"id": task_id, "title": clean_title}
        if app.config["EXPORT_PATH"]:
            export_tasks(app.config["DB_PATH"], app.config["EXPORT_PATH"])

        return jsonify(task), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        with sqlite3.connect(Path(app.config["DB_PATH"])) as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
            if cursor.rowcount == 0:
                return jsonify({"error": "Завдання не знайдено"}), 404

        if app.config["EXPORT_PATH"]:
            export_tasks(app.config["DB_PATH"], app.config["EXPORT_PATH"])

        return jsonify({"deleted_id": task_id}), 200

    return app