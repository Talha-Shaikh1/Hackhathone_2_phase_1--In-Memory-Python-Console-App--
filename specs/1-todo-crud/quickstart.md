# Quickstart: Todo Console App Basic Task CRUD

## Prerequisites
- Python 3.13 or higher
- UV package manager installed

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any): `uv sync` (or `pip install -r requirements.txt`)
4. Run the application: `uv run src/main.py` (or `python src/main.py`)

## Getting Started
1. Launch the application to see the main menu
2. Select option 1 to add a new task
3. Enter a title and optional description when prompted
4. Use other menu options to view, update, delete, or mark tasks as complete

## Basic Usage
- **Add Task**: Select option 1, enter title and description
- **View Tasks**: Select option 2 to see all tasks with their status
- **Update Task**: Select option 3, enter task ID and new details
- **Delete Task**: Select option 4, enter task ID to remove
- **Mark Complete**: Select option 5, enter task ID to toggle completion status
- **Exit**: Select option 6 to quit the application

## Example Workflow
```
Welcome to the Todo App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Exit
Choose an option: 1
Enter task title: Buy groceries
Enter task description (optional): Get milk, bread, and eggs
Task added with ID: 1

Choose an option: 2
Tasks:
ID: 1 | [ ] Buy groceries - Get milk, bread, and eggs
```

## Troubleshooting
- If you get a "command not found" error for UV, install it first: `pip install uv`
- If the application fails to start, ensure Python 3.13+ is installed
- For input errors, ensure you're providing the expected data types (e.g., numbers for task IDs)