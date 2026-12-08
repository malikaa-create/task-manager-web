"""
models.py — Task, UrgentTask, User classes.

Same data model as the original console project (Task, UrgentTask, User —
Inheritance + Polymorphism), with two additions needed for the web app:

  • every Task now carries a unique `id` (titles alone are not safe to use
    in a URL, e.g. duplicate titles or special characters);
  • an `update()` method so the web "Edit Task" page can change a task's
    fields in place instead of deleting and re-creating it.
"""

import uuid


class Task:
    """Represents a regular task in the system."""

    def __init__(self, title: str, description: str, due_date: str, category: str,
                 task_id: str = None, completed: bool = False):
        self.id = task_id or uuid.uuid4().hex[:8]
        self.title = title
        self.description = description
        self.due_date = due_date
        self.category = category
        self.completed = completed

    def display_info(self):
        status = "Done" if self.completed else "Pending"
        print(
            f"[{status}] {self.title} | {self.category} | Due: {self.due_date}\n"
            f"    {self.description}"
        )

    def mark_complete(self):
        self.completed = True

    def update(self, title=None, description=None, due_date=None, category=None):
        """Edit task fields in place (used by the web Edit Task feature)."""
        if title:
            self.title = title
        if description is not None:
            self.description = description
        if due_date:
            self.due_date = due_date
        if category is not None:
            self.category = category

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": "task",
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "category": self.category,
            "completed": self.completed,
        }


class UrgentTask(Task):
    """Represents a high-priority task (inherits from Task — Inheritance + Polymorphism)."""

    def __init__(self, title: str, description: str, due_date: str, category: str,
                 priority_level: int, task_id: str = None, completed: bool = False):
        super().__init__(title, description, due_date, category, task_id, completed)
        self.priority_level = priority_level  # 1 = highest priority

    def display_info(self):
        status = "Done" if self.completed else "Pending"
        print(
            f"[{status}] URGENT (P{self.priority_level}) {self.title} | "
            f"{self.category} | Due: {self.due_date}\n"
            f"    {self.description}"
        )

    def update(self, title=None, description=None, due_date=None, category=None,
               priority_level=None):
        super().update(title, description, due_date, category)
        if priority_level:
            self.priority_level = priority_level

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["type"] = "urgent"
        data["priority_level"] = self.priority_level
        return data


class User:
    """Represents a user who owns tasks."""

    def __init__(self, name: str, user_id: str):
        self.name = name
        self.user_id = user_id

    def display_info(self):
        print(f"User: {self.name} | ID: {self.user_id}")

    def to_dict(self) -> dict:
        return {"name": self.name, "user_id": self.user_id}
