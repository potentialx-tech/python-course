# Task API with FastAPI and SQLite
import sqlite3
from contextlib import contextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

DATABASE = "tasks.db"
SQL_TABLE = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        done INTEGER NOT NULL DEFAULT 0
    )
"""
app = FastAPI()


class NewTask(BaseModel):
    title: str


@contextmanager
def database():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    try:
        with connection:
            connection.execute(SQL_TABLE)
            yield connection
    finally:
        connection.close()


def as_dict(row):
    done = bool(row["done"])
    return {"id": row["id"], "title": row["title"], "done": done}


@app.get("/tasks")
def list_tasks():
    with database() as db:
        rows = db.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return [as_dict(row) for row in rows]


@app.post("/tasks", status_code=201)
def create(task: NewTask):
    with database() as db:
        sql = "INSERT INTO tasks (title) VALUES (?)"
        cursor = db.execute(sql, (task.title,))
    return {"id": cursor.lastrowid, "title": task.title, "done": False}


@app.put("/tasks/{task_id}/done")
def mark_done(task_id: int):
    with database() as db:
        sql = "UPDATE tasks SET done = 1 WHERE id = ?"
        cursor = db.execute(sql, (task_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, "done": True}
