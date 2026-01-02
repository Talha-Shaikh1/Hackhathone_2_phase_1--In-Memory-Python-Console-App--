"""
Task service providing business logic for task operations.
"""
from typing import List, Optional
from src.models.task import Task


class TaskService:
    """
    Provides business logic for task operations using in-memory storage.
    """

    def __init__(self):
        """Initialize the task service with an empty task list and ID counter."""
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The title of the task (required)
            description: The description of the task (optional)

        Returns:
            The newly created Task object with assigned ID

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        # Validate title before creating task
        if not title or not title.strip():
            raise ValueError("Title must not be empty or contain only whitespace")

        # Create task with auto-incremented ID
        task = Task(self._next_id, title, description, completed=False)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if task was updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Use existing values if new values are not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description

        # Update the task (this will also validate the new title if provided)
        if title is not None or description is not None:
            # Create a temporary task to validate the new values
            if title is not None:
                temp_task = Task(task.id, new_title, new_description, task.completed)
                task.title = temp_task.title
                task.description = temp_task.description
            else:
                task.description = new_description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if task status was toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            The next ID that will be assigned to a new task
        """
        return self._next_id