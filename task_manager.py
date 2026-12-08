"""
task_manager.py — TaskManager class: the core business-logic layer.

Collections used:
  • List  — self.tasks, self.users
  • Dict  — serialised task/user records
  • Set   — self.categories (unique category names)
  • Tuple — used in statistics summary

This is the same business logic as the original console project. The only
addition is a set of id-based lookup/edit methods (get_task, edit_task)
needed because a web app addresses tasks by URL (/edit/<id>), not by
re-typing the title at a prompt.
"""

from models import Task, UrgentTask, User
from file_handler import save_to_file, load_from_file
from utils import log_action, pending_tasks_gen, task_in_category, task_summary


class TaskManager:
    def __init__(self):
        self.tasks: list = []        # List of Task / UrgentTask objects
        self.users: list = []        # List of User objects
        self.categories: set = set() # Set of unique category names

    # ── Task operations ───────────────────────────────────────────────────

    @log_action
    def add_task(self, title: str, description: str, due_date: str, category: str) -> Task:
        """Create and store a regular task."""
        task = Task(title, description, due_date, category)
        self.tasks.append(task)
        self.categories.add(category)
        return task

    @log_action
    def add_urgent_task(self, title: str, description: str, due_date: str,
                        category: str, priority_level: int) -> UrgentTask:
        """Create and store an urgent (high-priority) task."""
        task = UrgentTask(title, description, due_date, category, priority_level)
        self.tasks.append(task)
        self.categories.add(category)
        return task

    def get_task(self, task_id: str):
        """Look up a task by its unique id. Returns None if not found."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    @log_action
    def edit_task(self, task_id: str, **fields) -> bool:
        """Edit an existing task in place. Returns True if found and updated."""
        task = self.get_task(task_id)
        if task is None:
            return False
        task.update(**fields)
        if fields.get("category"):
            self.categories.add(fields["category"])
        return True

    def complete_task(self, task_id: str) -> bool:
        """Mark a task as completed by its id."""
        task = self.get_task(task_id)
        if task is None:
            return False
        task.mark_complete()
        return True

    def delete_task(self, task_id: str) -> bool:
        """Remove a task from the list by its id."""
        task = self.get_task(task_id)
        if task is None:
            return False
        self.tasks.remove(task)
        return True

    def search_tasks(self, keyword: str) -> list:
        """Search tasks by keyword in title or description (uses filter + lambda)."""
        keyword_lower = keyword.lower()
        return list(filter(
            lambda t: keyword_lower in t.title.lower() or keyword_lower in t.description.lower(),
            self.tasks
        ))

    def view_by_category(self, category: str) -> list:
        """Return tasks filtered by category (uses lambda helper)."""
        return [t for t in self.tasks if task_in_category(t, category)]

    def view_pending_tasks(self) -> list:
        """Return all pending tasks using the generator from utils."""
        return list(pending_tasks_gen(self.tasks))

    def get_statistics(self) -> tuple:
        """Return task statistics as a tuple: (total, done, pending, urgent)."""
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t.completed)
        pending = total - done
        urgent = sum(1 for t in self.tasks if isinstance(t, UrgentTask))
        return (total, done, pending, urgent)

    def view_categories(self) -> list:
        """Return all unique categories (stored as a Set), sorted for display."""
        return sorted(self.categories)

    # ── User operations ─────────────────────────────────────────────────────

    def add_user(self, name: str, user_id: str) -> User:
        """Register a new user."""
        user = User(name, user_id)
        self.users.append(user)
        return user

    def view_users(self) -> list:
        """Return all registered users."""
        return self.users

    # ── Persistence ─────────────────────────────────────────────────────────

    def save_data(self) -> None:
        """Serialize and save all tasks and users to JSON."""
        data = {
            "tasks": [t.to_dict() for t in self.tasks],
            "users": [u.to_dict() for u in self.users],
        }
        save_to_file(data)

    def load_data(self) -> None:
        """Deserialize tasks and users from JSON."""
        data = load_from_file()
        self.tasks = []
        self.users = []
        self.categories = set()

        for item in data.get("tasks", []):
            if item["type"] == "urgent":
                task = UrgentTask(
                    item["title"], item["description"],
                    item["due_date"], item["category"],
                    item["priority_level"],
                    task_id=item.get("id"),
                    completed=item["completed"],
                )
            else:
                task = Task(
                    item["title"], item["description"],
                    item["due_date"], item["category"],
                    task_id=item.get("id"),
                    completed=item["completed"],
                )
            self.tasks.append(task)
            self.categories.add(item["category"])

        for item in data.get("users", []):
            self.users.append(User(item["name"], item["user_id"]))
