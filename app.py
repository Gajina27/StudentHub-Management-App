
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "student_management_secret_key"

DATABASE = "students.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            department TEXT NOT NULL,
            year INTEGER NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def index():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    if search:
        students = conn.execute("""
            SELECT * FROM students
            WHERE name LIKE ?
            OR email LIKE ?
            OR department LIKE ?
            ORDER BY id DESC
        """, (f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()
    else:
        students = conn.execute("""
            SELECT * FROM students ORDER BY id DESC
        """).fetchall()

    total = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    departments = conn.execute(
        "SELECT COUNT(DISTINCT department) FROM students"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total=total,
        departments=departments,
        search=search
    )


@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        department = request.form["department"].strip()
        year = request.form["year"]
        phone = request.form["phone"].strip()

        if not all([name, email, department, year, phone]):
            flash("Please fill all fields.", "error")
            return redirect(url_for("add_student"))

        try:
            year = int(year)

            if year < 1 or year > 6:
                raise ValueError

        except ValueError:
            flash("Enter a valid academic year.", "error")
            return redirect(url_for("add_student"))

        conn = get_db_connection()

        try:
            conn.execute("""
                INSERT INTO students
                (name, email, department, year, phone)
                VALUES (?, ?, ?, ?, ?)
            """, (name, email, department, year, phone))

            conn.commit()
            flash("Student added successfully!", "success")

        except sqlite3.IntegrityError:
            flash("Email already exists!", "error")

        finally:
            conn.close()

        return redirect(url_for("index"))

    return render_template(
        "student_form.html",
        title="Add New Student",
        student=None
    )


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (id,)
    ).fetchone()

    if student is None:
        conn.close()
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        department = request.form["department"].strip()
        year = request.form["year"]
        phone = request.form["phone"].strip()

        if not all([name, email, department, year, phone]):
            conn.close()
            flash("Please fill all fields.", "error")
            return redirect(url_for("edit_student", id=id))

        try:
            year = int(year)

            if year < 1 or year > 6:
                raise ValueError

        except ValueError:
            conn.close()
            flash("Enter a valid academic year.", "error")
            return redirect(url_for("edit_student", id=id))

        try:
            conn.execute("""
                UPDATE students
                SET name=?, email=?, department=?,
                    year=?, phone=?
                WHERE id=?
            """, (name, email, department, year, phone, id))

            conn.commit()
            flash("Student updated successfully!", "success")

        except sqlite3.IntegrityError:
            flash("Email already exists!", "error")

        finally:
            conn.close()

        return redirect(url_for("index"))

    conn.close()

    return render_template(
        "student_form.html",
        title="Edit Student",
        student=student
    )


@app.route("/delete/<int:id>", methods=["POST"])
def delete_student(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    flash("Student deleted successfully!", "success")

    return redirect(url_for("index"))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
