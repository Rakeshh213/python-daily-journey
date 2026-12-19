import sqlite3
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DB_NAME = "office.db"


def get_db():
  conn = sqlite3.connect(DB_NAME)
  conn.row_factory = sqlite3.Row
  return conn


def init_db():
  conn = get_db()
  conn.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            department TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """)
  conn.commit()
  conn.close()


@app.route("/")
def index():
  conn = get_db()
  employees = conn.execute("SELECT * FROM employees ORDER BY id DESC").fetchall()
  conn.close()
  return render_template("index.html", employees=employees)


@app.route("/add", methods=["POST"])
def add_employee():
  name = request.form["name"].strip()
  role = request.form["role"].strip()
  department = request.form["department"].strip()
  email = request.form["email"].strip()

  if name and role and department and email:
    conn = get_db()
    conn.execute(
        "INSERT INTO employees (name, role, department, email) VALUES (?, ?,"
        " ?, ?)",
        (name, role, department, email),
    )
    conn.commit()
    conn.close()

  return redirect(url_for("index"))


@app.route("/delete/<int:emp_id>", methods=["POST"])
def delete_employee(emp_id):
  conn = get_db()
  conn.execute("DELETE FROM employees WHERE id = ?", (emp_id,))
  conn.commit()
  conn.close()
  return redirect(url_for("index"))


if __name__ == "__main__":
  init_db()
  app.run(debug=True)