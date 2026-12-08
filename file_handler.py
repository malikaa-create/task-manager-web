"""
file_handler.py — Save and load data using JSON (File Handling requirement).
"""

import json
import os

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks_data.json")


def save_to_file(data: dict) -> None:
    """Persist tasks and users to a JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_from_file() -> dict:
    """Load tasks and users from a JSON file. Returns empty structure if missing."""
    if not os.path.exists(FILE_NAME):
        return {"tasks": [], "users": []}
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)
