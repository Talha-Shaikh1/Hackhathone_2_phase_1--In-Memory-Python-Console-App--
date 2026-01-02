"""
Unit tests for the TaskService.
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskService:
    """Test cases for the TaskService."""

    def test_add_task_with_title_only(self):
        """Test adding a task with only a title."""
        service = TaskService()
        task = service.add_task("Test Title")

        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description is None
        assert task.completed is False
        assert len(service.get_all_tasks()) == 1

    def test_add_task_with_title_and_description(self):
        """Test adding a task with title and description."""
        service = TaskService()
        task = service.add_task("Test Title", "Test Description")

        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        assert len(service.get_all_tasks()) == 1

    def test_add_task_with_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError."""
        service = TaskService()
        with pytest.raises(ValueError, match="Title must not be empty or contain only whitespace"):
            service.add_task("")

    def test_add_multiple_tasks_increments_ids(self):
        """Test that adding multiple tasks increments IDs properly."""
        service = TaskService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        tasks = service.get_all_tasks()
        assert len(tasks) == 3

    def test_get_task_by_id(self):
        """Test retrieving a task by its ID."""
        service = TaskService()
        added_task = service.add_task("Test Task", "Test Description")

        retrieved_task = service.get_task_by_id(added_task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description
        assert retrieved_task.completed == added_task.completed

    def test_get_task_by_id_returns_none_if_not_found(self):
        """Test that get_task_by_id returns None if task doesn't exist."""
        service = TaskService()
        service.add_task("Test Task")

        non_existent_task = service.get_task_by_id(999)
        assert non_existent_task is None

    def test_get_all_tasks_returns_copy_of_list(self):
        """Test that get_all_tasks returns a copy of the internal list."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()
        original_length = len(tasks)

        # Modify the returned list
        tasks.append("dummy")

        # Internal list should not be affected
        assert len(service.get_all_tasks()) == original_length

    def test_get_next_id(self):
        """Test that get_next_id returns the correct next ID."""
        service = TaskService()
        assert service.get_next_id() == 1

        service.add_task("Task 1")
        assert service.get_next_id() == 2

        service.add_task("Task 2")
        assert service.get_next_id() == 3

    def test_toggle_task_completion(self):
        """Test toggling task completion status."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Initially should be incomplete
        assert task.completed is False

        # Toggle to complete
        result = service.toggle_task_completion(task.id)
        assert result is True
        assert task.completed is True

        # Toggle back to incomplete
        result = service.toggle_task_completion(task.id)
        assert result is True
        assert task.completed is False

    def test_toggle_task_completion_nonexistent_task(self):
        """Test toggling completion status for a non-existent task."""
        service = TaskService()
        result = service.toggle_task_completion(999)
        assert result is False

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        success = service.update_task(original_task.id, "New Title")
        assert success is True

        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        success = service.update_task(original_task.id, description="New Description")
        assert success is True

        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_both_fields(self):
        """Test updating both title and description of a task."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        success = service.update_task(original_task.id, "New Title", "New Description")
        assert success is True

        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_nonexistent_task(self):
        """Test updating a non-existent task."""
        service = TaskService()
        success = service.update_task(999, "New Title", "New Description")
        assert success is False

    def test_update_task_with_invalid_title(self):
        """Test updating a task with an invalid title."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        # Try to update with an empty title
        try:
            success = service.update_task(original_task.id, "")
            # If it doesn't raise an exception, the test should fail
            assert False, "Expected ValueError was not raised"
        except ValueError:
            # This is expected behavior
            pass

    def test_delete_task_success(self):
        """Test successfully deleting a task."""
        service = TaskService()
        task = service.add_task("Test Task", "Test Description")

        # Verify the task exists
        assert len(service.get_all_tasks()) == 1
        assert service.get_task_by_id(task.id) is not None

        # Delete the task
        result = service.delete_task(task.id)
        assert result is True

        # Verify the task is gone
        assert len(service.get_all_tasks()) == 0
        assert service.get_task_by_id(task.id) is None

    def test_delete_task_nonexistent(self):
        """Test deleting a non-existent task."""
        service = TaskService()
        result = service.delete_task(999)
        assert result is False

    def test_delete_task_and_add_new_task_id_increment(self):
        """Test that deleting a task and adding a new one continues ID incrementation properly."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Verify IDs
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        # Delete middle task
        result = service.delete_task(2)
        assert result is True

        # Add a new task - should get the next ID in sequence
        task4 = service.add_task("Task 4")
        assert task4.id == 4

        # Verify remaining tasks
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 3  # task1, task3, task4