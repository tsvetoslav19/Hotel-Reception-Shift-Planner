import sqlite3
from contextlib import contextmanager
from datetime import date
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "group8-course-project"  # needed for flash messages

DB_FILE = Path(__file__).with_name("shifts.db")
SHIFTS = {"Morning": "07:00-15:00", "Evening": "15:00-23:00", "Night": "23:00-07:00"}
DUPLICATE_MESSAGE = "This employee already has this shift on the selected date."


@contextmanager
def get_db():
    """Open the database, save the changes and always close it again."""
    db = sqlite3.connect(DB_FILE)
    db.row_factory = sqlite3.Row
    try:
        yield db
        db.commit()
    finally:
        db.close()


def init_db():
    """Create the assignments table the first time the app runs."""
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                employee TEXT NOT NULL,
                work_date TEXT NOT NULL,
                shift_type TEXT NOT NULL,
                UNIQUE(employee, work_date, shift_type)
            )
        """)


def validate_form(form):
    """Return (values, None) when the form is valid, otherwise (None, error message)."""
    employee = form.get("employee", "").strip()
    work_date = form.get("work_date", "").strip()
    shift_type = form.get("shift_type", "")
    if not employee or len(employee) > 50:
        return None, "Enter an employee name (maximum 50 characters)."
    try:
        date.fromisoformat(work_date)
    except ValueError:
        return None, "Choose a valid date."
    if shift_type not in SHIFTS:
        return None, "Choose a valid shift."
    return (employee, work_date, shift_type), None


@app.get("/")
def home():
    init_db()
    with get_db() as db:
        assignments = db.execute("""
            SELECT * FROM assignments
            ORDER BY work_date,
            CASE shift_type WHEN 'Morning' THEN 1 WHEN 'Evening' THEN 2 ELSE 3 END,
            employee
        """).fetchall()
    return render_template("index.html", assignments=assignments, shifts=SHIFTS, today=date.today().isoformat())


@app.post("/add")
def add_shift():
    values, error = validate_form(request.form)
    if error:
        flash(error, "error")
        return redirect(url_for("home"))
    init_db()
    try:
        with get_db() as db:
            db.execute("INSERT INTO assignments (employee, work_date, shift_type) VALUES (?, ?, ?)", values)
        flash("Shift added.", "success")
    except sqlite3.IntegrityError:
        flash(DUPLICATE_MESSAGE, "error")
    return redirect(url_for("home"))


@app.route("/edit/<int:assignment_id>", methods=["GET", "POST"])
def edit_shift(assignment_id):
    init_db()
    with get_db() as db:
        item = db.execute("SELECT * FROM assignments WHERE id = ?", (assignment_id,)).fetchone()
    if item is None:
        flash("Assignment not found.", "error")
        return redirect(url_for("home"))
    if request.method == "POST":
        values, error = validate_form(request.form)
        if error:
            flash(error, "error")
        else:
            try:
                with get_db() as db:
                    db.execute("UPDATE assignments SET employee = ?, work_date = ?, shift_type = ? WHERE id = ?",
                               (*values, assignment_id))
                flash("Shift updated.", "success")
                return redirect(url_for("home"))
            except sqlite3.IntegrityError:
                flash(DUPLICATE_MESSAGE, "error")
    return render_template("edit.html", item=item, shifts=SHIFTS)


@app.post("/delete/<int:assignment_id>")
def delete_shift(assignment_id):
    init_db()
    with get_db() as db:
        db.execute("DELETE FROM assignments WHERE id = ?", (assignment_id,))
    flash("Shift removed.", "success")
    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(debug=False)
