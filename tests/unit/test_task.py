"""
Unit tests for the Task model.
"""
import pytest
from src.models.task import Task


class TestTask:
    """Test cases for the Task model."""

    def test_create_task_with_required_fields(self):
        """Test creating a task with required fields."""
        task = Task(1, "Test Title")
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description is None
        assert task.completed is False

    def test_create_task_with_all_fields(self):
        """Test creating a task with all fields."""
        task = Task(1, "Test Title", "Test Description", True)
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is True

    def test_create_task_with_empty_title_raises_error(self):
        """Test that creating a task with an empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty or contain only whitespace"):
            Task(1, "")

    def test_create_task_with_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title must not be empty or contain only whitespace"):
            Task(1, "   ")

    def test_create_task_with_long_title_raises_error(self):
        """Test that creating a task with a title exceeding 200 characters raises ValueError."""
        long_title = "x" * 201
        with pytest.raises(ValueError, match="Title must not exceed 200 characters"):
            Task(1, long_title)

    def test_create_task_with_long_description_raises_error(self):
        """Test that creating a task with a description exceeding 1000 characters raises ValueError."""
        long_description = "x" * 1001
        with pytest.raises(ValueError, match="Description must not exceed 1000 characters"):
            Task(1, "Test Title", long_description)

    def test_task_equality(self):
        """Test task equality comparison."""
        task1 = Task(1, "Title", "Description", False)
        task2 = Task(1, "Title", "Description", False)
        assert task1 == task2

    def test_task_inequality_different_id(self):
        """Test task inequality with different IDs."""
        task1 = Task(1, "Title", "Description", False)
        task2 = Task(2, "Title", "Description", False)
        assert task1 != task2

    def test_task_repr(self):
        """Test task string representation."""
        task = Task(1, "Test Title", "Test Description", True)
        expected = "Task(id=1, title='Test Title', description='Test Description', completed=True)"
        assert repr(task) == expected