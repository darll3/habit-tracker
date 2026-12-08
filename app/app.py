import os
import time
import pymysql
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <title>Трекер привычек</title>
</head>
<body>
  <h1>Трекер привычек</h1>
  <form method="post" action="/add">
    <input name="title" placeholder="Новая привычка" required>
    <button type="submit">Добавить</button>
  </form>
  <ul>
    {% for h in habits %}
      <li>
        {{ h.title }} — выполнено: {{ h.done_count }} раз
        <a href="/inc/{{ h.id }}">[+1]</a>
        <a href="/delete/{{ h.id }}">[x]</a>
      </li>
    {% endfor %}
  </ul>
</body>
</html>
"""


def get_conn():
    for _ in range(30):
        try:
            return pymysql.connect(
                host=os.environ.get("DB_HOST", "db"),
                user=os.environ.get("DB_USER", "app"),
                password=os.environ.get("DB_PASSWORD", ""),
                database=os.environ.get("DB_NAME", "habits"),
                charset="utf8mb4",
                autocommit=True,
                cursorclass=pymysql.cursors.DictCursor,
            )
        except Exception:
            time.sleep(1)
    raise RuntimeError("Database is not available")


def init_db():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS habits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255) NOT NULL,
                    done_count INT NOT NULL DEFAULT 0
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
                """
            )


@app.get("/")
def index():
    init_db()
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, title, done_count FROM habits ORDER BY id DESC")
            habits = cur.fetchall()
    return render_template_string(HTML, habits=habits)


@app.post("/add")
def add_habit():
    title = request.form.get("title", "").strip()
    if title:
        init_db()
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("INSERT INTO habits (title) VALUES (%s)", (title,))
    return redirect("/")


@app.get("/inc/<int:habit_id>")
def inc_habit(habit_id):
    init_db()
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("UPDATE habits SET done_count = done_count + 1 WHERE id = %s", (habit_id,))
    return redirect("/")


@app.get("/delete/<int:habit_id>")
def delete_habit(habit_id):
    init_db()
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM habits WHERE id = %s", (habit_id,))
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)