"""
app.py — Flask entry point for the Task Manager WEB application.

Routes cover every requirement of the assignment's Web Project track:
add, view, edit, delete, and search/filter.

The underlying business logic (TaskManager, Task, UrgentTask, User) is
unchanged from the original console project — this file is the only new
piece, translating console menu choices into HTTP routes + HTML templates.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, redirect, url_for, flash

from task_manager import TaskManager
from utils import validate_date, format_title

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)

manager = TaskManager()
manager.load_data()


# ── Home page: view all tasks + search/filter ──────────────────────────────

@app.route("/")
def index():
    keyword = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    status = request.args.get("status", "").strip()  # "", "pending", "completed"

    tasks = manager.tasks

    if keyword:
        tasks = manager.search_tasks(keyword)
    if category:
        tasks = [t for t in tasks if t.category.lower() == category.lower()]
    if status == "pending":
        tasks = [t for t in tasks if not t.completed]
    elif status == "completed":
        tasks = [t for t in tasks if t.completed]

    # Show urgent tasks first, then by due date (simple sort for readability)
    tasks = sorted(tasks, key=lambda t: (t.completed, t.due_date))

    return render_template(
        "index.html",
        tasks=tasks,
        categories=manager.view_categories(),
        keyword=keyword,
        category=category,
        status=status,
        is_urgent=lambda t: hasattr(t, "priority_level"),
    )


# ── Add task ─────────────────────────────────────────────────────────────

@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        title = format_title(request.form.get("title", "").strip())
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "").strip()
        category = request.form.get("category", "").strip() or "General"
        is_urgent = request.form.get("is_urgent") == "on"
        priority = request.form.get("priority", "2")

        if not title:
            flash("Title is required.", "error")
            return render_template("add_task.html", form=request.form)

        if not validate_date(due_date):
            flash("Due date must be a valid date in YYYY-MM-DD format.", "error")
            return render_template("add_task.html", form=request.form)

        if is_urgent:
            try:
                priority_level = int(priority)
                if priority_level not in (1, 2, 3):
                    raise ValueError
            except ValueError:
                flash("Priority must be 1, 2 or 3.", "error")
                return render_template("add_task.html", form=request.form)
            manager.add_urgent_task(title, description, due_date, category, priority_level)
        else:
            manager.add_task(title, description, due_date, category)

        manager.save_data()
        flash(f'Task "{title}" added successfully.', "success")
        return redirect(url_for("index"))

    return render_template("add_task.html", form={})


# ── Edit task ────────────────────────────────────────────────────────────

@app.route("/edit/<task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    task = manager.get_task(task_id)
    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = format_title(request.form.get("title", "").strip())
        description = request.form.get("description", "").strip()
        due_date = request.form.get("due_date", "").strip()
        category = request.form.get("category", "").strip()

        if not validate_date(due_date):
            flash("Due date must be a valid date in YYYY-MM-DD format.", "error")
            return render_template("edit_task.html", task=task)

        fields = dict(title=title, description=description, due_date=due_date, category=category)

        if hasattr(task, "priority_level"):
            try:
                priority_level = int(request.form.get("priority", task.priority_level))
                if priority_level not in (1, 2, 3):
                    raise ValueError
                fields["priority_level"] = priority_level
            except ValueError:
                flash("Priority must be 1, 2 or 3.", "error")
                return render_template("edit_task.html", task=task)

        manager.edit_task(task_id, **fields)
        manager.save_data()
        flash(f'Task "{title}" updated successfully.', "success")
        return redirect(url_for("index"))

    return render_template("edit_task.html", task=task)


# ── Delete task ──────────────────────────────────────────────────────────

@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):
    task = manager.get_task(task_id)
    title = task.title if task else "Task"
    if manager.delete_task(task_id):
        manager.save_data()
        flash(f'Task "{title}" deleted.', "success")
    else:
        flash("Task not found.", "error")
    return redirect(url_for("index"))


# ── Mark complete ───────────────────────────────────────────────────────

@app.route("/complete/<task_id>", methods=["POST"])
def complete_task(task_id):
    if manager.complete_task(task_id):
        manager.save_data()
        flash("Task marked as completed.", "success")
    else:
        flash("Task not found.", "error")
    return redirect(url_for("index"))


# ── Statistics ───────────────────────────────────────────────────────────

@app.route("/stats")
def stats():
    total, done, pending, urgent = manager.get_statistics()
    return render_template(
        "stats.html",
        total=total, done=done, pending=pending, urgent=urgent,
        categories=manager.view_categories(),
    )


# ── Users ────────────────────────────────────────────────────────────────

@app.route("/users", methods=["GET", "POST"])
def users():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        user_id = request.form.get("user_id", "").strip()
        if not name or not user_id:
            flash("Name and User ID are both required.", "error")
        else:
            manager.add_user(name, user_id)
            manager.save_data()
            flash(f'User "{name}" registered successfully.', "success")
        return redirect(url_for("users"))

    return render_template("users.html", users=manager.view_users())


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
