import sqlite3

with sqlite3.connect("tasks.db") as db:
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)")
    db.execute("INSERT INTO tasks (title) VALUES (?)", ("Изучить SQL",))
    for row in db.execute("SELECT id, title, done FROM tasks"):
        print(row)
    db.execute("UPDATE tasks SET done = 1 WHERE title = ?", ("Изучить SQL",))
    db.execute("DELETE FROM tasks WHERE done = 1")
    print("Оставшиеся задачи:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
