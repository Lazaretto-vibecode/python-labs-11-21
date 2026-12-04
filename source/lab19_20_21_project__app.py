import os
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB_PATH = os.environ.get("DB_PATH", "tasks.db")
def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/tasks")
def list_tasks():
    with connect() as con:
        return jsonify([dict(row) for row in con.execute("SELECT * FROM tasks ORDER BY id")])

@app.post("/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip() or len(title.strip()) > 100:
        return {"error": "Название должно содержать от 1 до 100 символов"}, 400
    with connect() as con:
        cursor = con.execute("INSERT INTO tasks(title) VALUES (?)", (title.strip(),))
        return {"id": cursor.lastrowid, "title": title.strip(), "done": 0}, 201

@app.put("/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("done"), bool):
        return {"error": "Поле done должно быть логическим"}, 400
    with connect() as con:
        cursor = con.execute("UPDATE tasks SET done=? WHERE id=?", (int(data["done"]), task_id))
        if not cursor.rowcount:
            return {"error": "Задача не найдена"}, 404
    return {"message": "Обновлено"}

@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    with connect() as con:
        cursor = con.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        if not cursor.rowcount:
            return {"error": "Задача не найдена"}, 404
    return {"message": "Удалено"}

init_db()
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
