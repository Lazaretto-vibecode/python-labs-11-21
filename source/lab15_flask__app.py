from flask import Flask, request, redirect, url_for, render_template_string
import sqlite3

app = Flask(__name__)
def db():
    connection = sqlite3.connect("tasks.db")
    connection.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)")
    return connection

@app.route("/", methods=["GET", "POST"])
def index():
    with db() as con:
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            if title:
                con.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
            return redirect(url_for("index"))
        tasks = con.execute("SELECT id, title, done FROM tasks").fetchall()
    return render_template_string("""<h1>Задачи</h1><form method="post"><input name="title" required><button>Добавить</button></form><ul>{% for id, title, done in tasks %}<li>{{ title }} {% if done %}(готово){% endif %} <form method="post" action="/toggle/{{ id }}" style="display:inline"><button>Изменить статус</button></form> <form method="post" action="/delete/{{ id }}" style="display:inline"><button>Удалить</button></form></li>{% endfor %}</ul>""", tasks=tasks)

@app.post("/toggle/<int:task_id>")
def toggle(task_id):
    with db() as con:
        con.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    return redirect(url_for("index"))

@app.post("/delete/<int:task_id>")
def delete(task_id):
    with db() as con:
        con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
