"""Helper utilities: validation, formatting, decorators, generators."""
import re
from datetime import datetime
from functools import wraps

def validate_date(date_str: str) -> bool:
    """Return True if date_str matches YYYY-MM-DD and is a real calendar date."""
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    if not re.match(pattern, date_str):
        return False
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def format_title(title: str) -> str:
    """Capitalize each word in a title."""
    return title.title()

def log_action(func):
    """Decorator that prints a log line every time a TaskManager method is called."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling '{func.__name__}'...")
        result = func(*args, **kwargs)
        print(f"[LOG] '{func.__name__}' finished.")
        return result
    return wrapper

def pending_tasks_gen(tasks: list):
    """Generator that yields only tasks that are NOT completed."""
    for task in tasks:
        if not task.completed:
            yield task

task_in_category = lambda task, cat: task.category.lower() == cat.lower()
task_summary = lambda task: f"{task.title} (Due: {task.due_date})"
