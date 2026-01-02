"""
Task model representing a single todo item.
"""
from typing import Optional


class Task:
    """
    Represents a single todo item with id, title, description, and completion status.
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id: Unique identifier for the task (auto-incremented)
            title: The main title/description of the task (required)
            description: Additional details about the task (optional)
            completed: Indicates whether the task is completed (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Title must not be empty or contain only whitespace")

        if len(title) > 200:
            raise ValueError("Title must not exceed 200 characters")

        if description and len(description) > 1000:
            raise ValueError("Description must not exceed 1000 characters")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed)