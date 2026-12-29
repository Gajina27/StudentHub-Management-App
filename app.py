
import os
import sqlite3
import csv
import io

from datetime import date
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, Response, send_file
)

from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from xml.sax.saxutils import escape


app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "student_management_secret_key"
)

DATABASE = os.environ.get(
    "DATABASE_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")
)


# DEPARTMENT OPTIONS
DEPARTMENTS = [
    "Information Technology",
    "Computer Science",
    "Electronics",
    "Mechanical",
    "Civil",
    "Electrical"
]


# OLD DEPARTMENT NAMES TO NEW NAMES
DEPARTMENT_MAPPING = {
    "IT": "Information Technology",
    "CSE": "Computer Science",
    "ECE": "Electronics",
    "EEE": "Electrical"
}


# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# DATABASE INITIALIZATION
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

    # CORRECT EXISTING DEPARTMENT NAMES
    for old_name, new_name in DEPARTMENT_MAPPING.items():
        conn.execute(
            "UPDATE students SET department = ? WHERE department = ?",
            (new_name, old_name)
        )

    conn.commit()
    conn.close()


# ADD SAMPLE STUDENTS
def add_sample_students():

    sample_students = [
        ("Arun Kumar", "arun.demo@example.com",
         "Computer Science", 1, "9000000001"),

        ("Priya Sharma", "priya.demo@example.com",
         "Information Technology", 2, "9000000002"),

        ("Rahul Kumar", "rahul.demo@example.com",
         "Electronics", 3, "9000000003"),

        ("Sneha Raj", "sneha.demo@example.com",
         "Electrical", 4, "9000000004"),

        ("Kavin Raj", "kavin.demo@example.com",
         "Information Technology", 3, "9000000005"),

        ("Divya S", "divya.demo@example.com",
         "Computer Science", 2, "9000000006"),

        ("Vishal M", "vishal.demo@example.com",
         "Electronics", 1, "9000000007"),

        ("Meena K", "meena.demo@example.com",
         "Electrical", 4, "9000000008")
    ]

    conn = get_db_connection()

    conn.executemany("""
        INSERT OR IGNORE INTO students
        (name, email, department, year, phone)
        VALUES (?, ?, ?, ?, ?)
    """, sample_students)

    conn.commit()
    conn.close()


# DASHBOARD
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
        """, (
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        )).fetchall()

    else:
        students = conn.execute("""
            SELECT * FROM students
            ORDER BY id DESC
        """).fetchall()

    total = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    departments = conn.execute(
        "SELECT COUNT(DISTINCT department) FROM students"
    ).fetchone()[0]

    department_data = conn.execute("""
        SELECT department, COUNT(*) AS student_count
        FROM students
        GROUP BY department
        ORDER BY student_count DESC
    """).fetchall()

    department_labels = [
        row["department"] for row in department_data
    ]

    department_counts = [
        row["student_count"] for row in department_data
    ]

    year_data = conn.execute("""
        SELECT year, COUNT(*) AS student_count
        FROM students
        GROUP BY year
        ORDER BY year ASC
    """).fetchall()

    year_labels = [
        "Year " + str(row["year"]) for row in year_data
    ]

    year_counts = [
        row["student_count"] for row in year_data
    ]

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total=total,
        departments=departments,
        search=search,
        department_labels=department_labels,
        department_counts=department_counts,
        year_labels=year_labels,
        year_counts=year_counts
    )


# CSV EXPORT
@app.route("/export-csv")
def export_csv():

    conn = get_db_connection()

    students = conn.execute("""
        SELECT id, name, email, department, year, phone
        FROM students
        ORDER BY id ASC
    """).fetchall()

    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Student ID",
        "Name",
        "Email",
        "Department",
        "Year",
        "Phone"
    ])

    for student in students:
        writer.writerow([
            student["id"],
            student["name"],
            student["email"],
            student["department"],
            student["year"],
            student["phone"]
        ])

    csv_data = "\ufeff" + output.getvalue()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=StudentHub_Students.csv"
        }
    )


# PDF EXPORT
@app.route("/export-pdf")
def export_pdf():

    conn = get_db_connection()

    students = conn.execute("""
        SELECT id, name, email, department, year, phone
        FROM students
        ORDER BY id ASC
    """).fetchall()

    total = len(students)

    conn.close()

    pdf_buffer = io.BytesIO()

    document = SimpleDocTemplate(
        pdf_buffer,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#1e3a8a"),
        alignment=TA_CENTER,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#64748b"),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    cell_style = ParagraphStyle(
        "TableCell",
        parent=styles["Normal"],
        fontSize=8,
        leading=11
    )

    story = []

    story.append(Paragraph("StudentHub", title_style))

    story.append(
        Paragraph(
            "Student Management System - Student Report",
            subtitle_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Report Date:</b> {date.today().strftime('%d-%m-%Y')}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Total Students:</b> {total}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    table_data = [[
        "Student ID",
        "Name",
        "Email",
        "Department",
        "Year",
        "Phone"
    ]]

    for student in students:
        table_data.append([
            str(student["id"]),
            Paragraph(escape(str(student["name"])), cell_style),
            Paragraph(escape(str(student["email"])), cell_style),
            Paragraph(escape(str(student["department"])), cell_style),
            str(student["year"]),
            str(student["phone"])
        ])

    if total == 0:
        table_data.append([
            Paragraph("No student records available.", cell_style),
            "", "", "", "", ""
        ])

    student_table = Table(
        table_data,
        colWidths=[
            25 * mm,
            40 * mm,
            65 * mm,
            40 * mm,
            20 * mm,
            35 * mm
        ],
        repeatRows=1
    )

    student_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.HexColor("#cbd5e1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#eff6ff")
        ]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(student_table)

    document.build(story)

    pdf_buffer.seek(0)

    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name="StudentHub_Student_Report.pdf",
        mimetype="application/pdf"
    )


# ADD STUDENT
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

        if department not in DEPARTMENTS:
            flash("Please select a valid department.", "error")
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
        student=None,
        departments=DEPARTMENTS
    )


# EDIT STUDENT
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

        if department not in DEPARTMENTS:
            conn.close()
            flash("Please select a valid department.", "error")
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
        student=student,
        departments=DEPARTMENTS
    )


# DELETE STUDENT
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


# INITIALIZE DATABASE
initialize_database()
add_sample_students()


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
