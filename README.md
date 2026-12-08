# Task Manager — Web Application

Academic Python / Flask project by Malika Amangeldi, Big Data Analysis student at Astana IT University. Original coursework, June 2026; publication adjustments made in December 2026.

A simple web-based task manager built with Flask, covering the required
**add, view, edit, delete, and search/filter** features for the Web
Project track of the Educational Practice assignment.

## Features

- Add regular and urgent (prioritized) tasks
- View all tasks, with search by keyword and filter by category/status
- Edit any task's title, description, due date, category, and priority
- Delete tasks
- Mark tasks as completed
- Register and view users
- Statistics dashboard (total / completed / pending / urgent tasks, categories)
- Data persisted to `tasks_data.json` between runs
- 17 automated unit tests (`tests.py`) covering models, business logic, and utilities

## Project structure

```
webapp/
├── app.py              # Flask routes (the web layer)
├── models.py            # Task, UrgentTask, User classes
├── task_manager.py      # TaskManager — core business logic
├── file_handler.py      # JSON save/load
├── utils.py              # date validation, formatting, decorator, generator, lambdas
├── tests.py              # unittest test suite
├── requirements.txt
├── tasks_data.json       # data file (generated at runtime; ignored by Git)
├── templates/            # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   ├── add_task.html
│   ├── edit_task.html
│   ├── users.html
│   └── stats.html
└── static/
    └── style.css
```

## Setup & run

```bash
pip install -r requirements.txt
python3 app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## Run the tests

```bash
python3 -m unittest tests.py -v
```

## Notes

This project began as a console application (see the original `main.py`
in the previous submission). The core data model and business logic were
reused; the web layer (`app.py` + templates) and an `edit` feature were
added to satisfy the Web Project track requirements.

## Local demo only

The application is a learning project with a shared task list and simple user records, not an authentication system. It is intended for local use. Debug mode is disabled and the Flask secret is taken from `SECRET_KEY` or generated at startup. Do not deploy it publicly without authentication, CSRF protection and proper persistent storage.
