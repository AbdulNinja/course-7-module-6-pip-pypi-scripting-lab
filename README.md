# Python Automation & Task Management CLI

## Project Overview

This project is a lightweight Python automation tool that demonstrates Python scripting, package management, Object-Oriented Programming (OOP), command-line interfaces, and external API integration.

It includes a task management CLI that allows users to add tasks, mark tasks as complete, and view their tasks directly from the terminal.

The project also includes a log-generation script that writes log entries to a dated text file and an API integration using the `requests` package.

## Features

- Add tasks for individual users.
- Mark tasks as completed.
- View tasks belonging to a specific user.
- Store tasks persistently using JSON.
- Generate dated log files automatically.
- Fetch data from an external API.
- Manage project dependencies using pip and requirements.txt.
- Automated testing using pytest.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- argparse
- JSON
- Requests
- pytest
- pip and PyPI

## Project Structure

```text
.
├── main.py
├── requirements.txt
├── pytest.ini
├── tasks.json
├── README.md
├── lib/
│   ├── __init__.py
│   ├── task_manager.py
│   └── generate_log.py
└── testing/
    ├── __init__.py
    ├── test_generate_log.py
    └── test_task_manager.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AbdulNinja/course-7-module-6-pip-pypi-scripting-lab
cd course-7-module-6-pip-pypi-scripting-lab
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Add a task

```bash
python main.py add-task --user Abdul --title "Learn Python"
```

### Complete a task

```bash
python main.py complete-task --user Abdul --task-id 1
```

### List tasks

```bash
python main.py list-tasks --user Abdul
```

## Log Generation and API Integration

Run the log-generation script:

```bash
python lib/generate_log.py
```

The script fetches a post from JSONPlaceholder and generates a dated log file containing sample activity entries.

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

## Data Storage

Tasks are stored locally in a JSON file named `tasks.json`. This allows task information to persist between separate CLI executions.

## API Integration

The project uses JSONPlaceholder to retrieve sample post data through the Python `requests` package.

API endpoint:

https://jsonplaceholder.typicode.com/posts/1

## Author

Abdullahi Siyad Ahmed