# Todo Console Application

A simple, in-memory console-based todo application with basic CRUD operations built using Python.

## Features

- Add new tasks with title and optional description
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Menu-driven interface

## Requirements

- Python 3.13 or higher
- No external dependencies (uses only standard library)

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python src/main.py
```

The application will start and present a menu with the following options:
1. Add Task - Add a new task with title and optional description
2. View Tasks - Display all tasks with their status
3. Update Task - Modify an existing task's title or description
4. Delete Task - Remove a task by its ID
5. Mark Task Complete/Incomplete - Toggle a task's completion status
6. Exit - Quit the application

## Project Structure

```
src/
├── main.py              # Main application entry point
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_service.py  # Business logic for task operations
└── cli/
    └── menu.py          # Menu interface and user interaction logic

tests/
├── unit/
│   ├── test_task.py     # Unit tests for Task model
│   └── test_task_service.py  # Unit tests for task service
└── integration/
    └── test_cli.py      # Integration tests for CLI interface
```

## Architecture

The application follows a layered architecture:
- **Models**: Define the data structures (Task model)
- **Services**: Contain the business logic (TaskService)
- **CLI**: Handle user interface and input/output (TodoMenu)

## Testing

To run the tests:
```bash
pytest
```

## License

[Specify license if applicable]