from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import os
from datetime import datetime, date

app = Flask(__name__)
DATABASE = "assignments.db"


# --------------------------------------------------------------------------- #
#  Database helpers                                                             #
# --------------------------------------------------------------------------- #

def get_db():
    """Open a database connection."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # lets us access columns by name
    return conn


def init_db():
    """Create the assignments table if it doesn't exist."""
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT    NOT NULL,
                subject     TEXT    NOT NULL,
                due_date    TEXT    NOT NULL,
                description TEXT,
                priority    TEXT    NOT NULL DEFAULT 'Medium',
                completed   INTEGER NOT NULL DEFAULT 0,
                created_at  TEXT    NOT NULL
            )
        """)
        conn.commit()


# --------------------------------------------------------------------------- #
#  Routes                                                                       #
# --------------------------------------------------------------------------- #

@app.route("/")
def index():
    """Main dashboard page."""
    filter_status = request.args.get("filter", "all")   # all | pending | completed | overdue
    filter_subject = request.args.get("subject", "all")
    sort_by = request.args.get("sort", "due_date")       # due_date | priority | subject | title

    today = date.today().isoformat()

    with get_db() as conn:
        # Build query dynamically
        query = "SELECT * FROM assignments WHERE 1=1"
        params = []

        if filter_status == "pending":
            query += " AND completed = 0 AND due_date >= ?"
            params.append(today)
        elif filter_status == "completed":
            query += " AND completed = 1"
        elif filter_status == "overdue":
            query += " AND completed = 0 AND due_date < ?"
            params.append(today)

        if filter_subject != "all":
            query += " AND subject = ?"
            params.append(filter_subject)

        # Sorting
        sort_map = {
            "due_date": "due_date ASC",
            "priority": "CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 WHEN 'Low' THEN 3 END ASC",
            "subject":  "subject ASC",
            "title":    "title ASC",
        }
        query += f" ORDER BY {sort_map.get(sort_by, 'due_date ASC')}"

        assignments = conn.execute(query, params).fetchall()

        # Stats for the counter cards
        total      = conn.execute("SELECT COUNT(*) FROM assignments").fetchone()[0]
        pending    = conn.execute("SELECT COUNT(*) FROM assignments WHERE completed=0 AND due_date>=?", (today,)).fetchone()[0]
        completed  = conn.execute("SELECT COUNT(*) FROM assignments WHERE completed=1").fetchone()[0]
        overdue    = conn.execute("SELECT COUNT(*) FROM assignments WHERE completed=0 AND due_date<?", (today,)).fetchone()[0]

        # All distinct subjects for the filter dropdown
        subjects = [r[0] for r in conn.execute("SELECT DISTINCT subject FROM assignments ORDER BY subject").fetchall()]

    return render_template(
        "index.html",
        assignments=assignments,
        today=today,
        total=total,
        pending=pending,
        completed=completed,
        overdue=overdue,
        subjects=subjects,
        filter_status=filter_status,
        filter_subject=filter_subject,
        sort_by=sort_by,
    )


@app.route("/add", methods=["GET", "POST"])
def add_assignment():
    """Add a new assignment."""
    if request.method == "POST":
        title       = request.form["title"].strip()
        subject     = request.form["subject"].strip()
        due_date    = request.form["due_date"]
        description = request.form.get("description", "").strip()
        priority    = request.form.get("priority", "Medium")
        created_at  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with get_db() as conn:
            conn.execute(
                "INSERT INTO assignments (title, subject, due_date, description, priority, completed, created_at) "
                "VALUES (?, ?, ?, ?, ?, 0, ?)",
                (title, subject, due_date, description, priority, created_at),
            )
            conn.commit()
        return redirect(url_for("index"))

    return render_template("add_edit.html", assignment=None, action="Add")


@app.route("/edit/<int:assignment_id>", methods=["GET", "POST"])
def edit_assignment(assignment_id):
    """Edit an existing assignment."""
    with get_db() as conn:
        assignment = conn.execute("SELECT * FROM assignments WHERE id=?", (assignment_id,)).fetchone()

    if assignment is None:
        return redirect(url_for("index"))

    if request.method == "POST":
        title       = request.form["title"].strip()
        subject     = request.form["subject"].strip()
        due_date    = request.form["due_date"]
        description = request.form.get("description", "").strip()
        priority    = request.form.get("priority", "Medium")

        with get_db() as conn:
            conn.execute(
                "UPDATE assignments SET title=?, subject=?, due_date=?, description=?, priority=? WHERE id=?",
                (title, subject, due_date, description, priority, assignment_id),
            )
            conn.commit()
        return redirect(url_for("index"))

    return render_template("add_edit.html", assignment=assignment, action="Edit")


@app.route("/toggle/<int:assignment_id>", methods=["POST"])
def toggle_complete(assignment_id):
    """Toggle an assignment's completed status."""
    with get_db() as conn:
        current = conn.execute("SELECT completed FROM assignments WHERE id=?", (assignment_id,)).fetchone()
        if current:
            new_status = 0 if current["completed"] else 1
            conn.execute("UPDATE assignments SET completed=? WHERE id=?", (new_status, assignment_id))
            conn.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:assignment_id>", methods=["POST"])
def delete_assignment(assignment_id):
    """Delete an assignment."""
    with get_db() as conn:
        conn.execute("DELETE FROM assignments WHERE id=?", (assignment_id,))
        conn.commit()
    return redirect(url_for("index"))


# --------------------------------------------------------------------------- #
#  Entry point                                                                  #
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    init_db()
    print("\n✅  Student Assignment Tracker is running!")
    print("📚  Open your browser and go to: http://127.0.0.1:5000\n")
    app.run(debug=True)
