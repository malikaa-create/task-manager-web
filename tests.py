"""Unit tests for the Task Manager web application."""
import unittest
from models import Task, UrgentTask, User
from task_manager import TaskManager
from utils import validate_date, format_title

class TestTaskModel(unittest.TestCase):
    def test_new_task_is_pending(self):
        task = Task("Read book", "Chapter 3", "2026-07-01", "Study")
        self.assertFalse(task.completed)

    def test_mark_complete(self):
        task = Task("Read book", "Chapter 3", "2026-07-01", "Study")
        task.mark_complete()
        self.assertTrue(task.completed)

    def test_urgent_task_is_subclass_of_task(self):
        urgent = UrgentTask("Submit report", "Final report", "2026-07-01", "Work", 1)
        self.assertIsInstance(urgent, Task)

    def test_urgent_task_priority_level(self):
        urgent = UrgentTask("Submit report", "Final report", "2026-07-01", "Work", 1)
        self.assertEqual(urgent.priority_level, 1)

    def test_task_to_dict(self):
        task = Task("Read book", "Chapter 3", "2026-07-01", "Study")
        data = task.to_dict()
        self.assertEqual(data["title"], "Read book")
        self.assertEqual(data["type"], "task")
        self.assertIn("id", data)

    def test_task_update(self):
        task = Task("Read book", "Chapter 3", "2026-07-01", "Study")
        task.update(title="Read two books")
        self.assertEqual(task.title, "Read two books")

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task(self):
        self.manager.add_task("Buy groceries", "Milk and eggs", "2026-07-02", "Personal")
        self.assertEqual(len(self.manager.tasks), 1)

    def test_complete_task_by_id(self):
        task = self.manager.add_task("Buy groceries", "Milk and eggs", "2026-07-02", "Personal")
        self.manager.complete_task(task.id)
        self.assertTrue(self.manager.get_task(task.id).completed)

    def test_delete_task_by_id(self):
        task = self.manager.add_task("Buy groceries", "Milk and eggs", "2026-07-02", "Personal")
        self.manager.delete_task(task.id)
        self.assertEqual(len(self.manager.tasks), 0)

    def test_edit_task(self):
        task = self.manager.add_task("Buy groceries", "Milk and eggs", "2026-07-02", "Personal")
        self.manager.edit_task(task.id, title="Buy groceries and snacks")
        self.assertEqual(self.manager.get_task(task.id).title, "Buy groceries and snacks")

    def test_category_set_behavior(self):
        self.manager.add_task("Task A", "desc", "2026-07-02", "Work")
        self.manager.add_task("Task B", "desc", "2026-07-03", "Work")
        self.assertEqual(len(self.manager.categories), 1)

    def test_search_tasks(self):
        self.manager.add_task("Buy groceries", "Milk and eggs", "2026-07-02", "Personal")
        self.manager.add_task("Read book", "Chapter 3", "2026-07-01", "Study")
        results = self.manager.search_tasks("milk")
        self.assertEqual(len(results), 1)

    def test_add_user(self):
        self.manager.add_user("Malika", "U001")
        self.assertEqual(len(self.manager.users), 1)

class TestUtils(unittest.TestCase):
    def test_valid_date(self):
        self.assertTrue(validate_date("2026-07-01"))

    def test_invalid_date_format(self):
        self.assertFalse(validate_date("01-07-2026"))

    def test_invalid_calendar_date(self):
        self.assertFalse(validate_date("2026-02-30"))

    def test_format_title(self):
        self.assertEqual(format_title("buy groceries"), "Buy Groceries")

if __name__ == "__main__":
    unittest.main(verbosity=2)
