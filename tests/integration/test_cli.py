"""
Integration tests for the CLI interface.
"""
from unittest.mock import patch
from io import StringIO
from src.cli.menu import TodoMenu


class TestCliIntegration:
    """Integration tests for the CLI interface."""

    def test_add_and_view_tasks_integration(self):
        """Test adding tasks and then viewing them."""
        menu = TodoMenu()

        # Add a few tasks
        menu.task_service.add_task("Task 1", "First task description")
        menu.task_service.add_task("Task 2", "Second task description")
        menu.task_service.add_task("Task 3")  # Task without description

        # Get all tasks
        tasks = menu.task_service.get_all_tasks()
        assert len(tasks) == 3

        # Verify each task exists
        titles = [task.title for task in tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles
        assert "Task 3" in titles

    def test_view_empty_task_list(self):
        """Test viewing tasks when the list is empty."""
        menu = TodoMenu()

        tasks = menu.task_service.get_all_tasks()
        assert len(tasks) == 0

    def test_add_and_view_single_task(self):
        """Test adding and viewing a single task."""
        menu = TodoMenu()

        # Add one task
        added_task = menu.task_service.add_task("Test Task", "Test Description")

        # Verify it can be retrieved
        all_tasks = menu.task_service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == added_task.id
        assert all_tasks[0].title == "Test Task"
        assert all_tasks[0].description == "Test Description"
        assert all_tasks[0].completed is False

    def test_task_lifecycle_add_update_view(self):
        """Test the full lifecycle: add, update, view."""
        menu = TodoMenu()

        # Add a task
        original_task = menu.task_service.add_task("Original Task", "Original Description")

        # Update the task
        success = menu.task_service.update_task(original_task.id, "Updated Task", "Updated Description")
        assert success is True

        # View and verify the updated task
        all_tasks = menu.task_service.get_all_tasks()
        assert len(all_tasks) == 1
        updated_task = all_tasks[0]
        assert updated_task.title == "Updated Task"
        assert updated_task.description == "Updated Description"

    def test_view_tasks_with_mixed_completion_status(self):
        """Test viewing tasks with different completion statuses."""
        menu = TodoMenu()

        # Add tasks
        task1 = menu.task_service.add_task("Pending Task", "Description for pending task")
        task2 = menu.task_service.add_task("Completed Task", "Description for completed task")

        # Mark one as complete
        menu.task_service.toggle_task_completion(task2.id)

        # View tasks and verify statuses
        all_tasks = menu.task_service.get_all_tasks()
        assert len(all_tasks) == 2

        pending_task = next((t for t in all_tasks if t.id == task1.id), None)
        completed_task = next((t for t in all_tasks if t.id == task2.id), None)

        assert pending_task is not None
        assert completed_task is not None
        assert pending_task.completed is False
        assert completed_task.completed is True

    def test_mark_task_complete_integration(self):
        """Test marking tasks as complete through the CLI."""
        menu = TodoMenu()

        # Add a task
        task = menu.task_service.add_task("Test Task", "Test Description")
        assert task.completed is False

        # Toggle completion status
        success = menu.task_service.toggle_task_completion(task.id)
        assert success is True

        # Verify the task is now complete
        updated_task = menu.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is True

        # Toggle again to make it incomplete
        success = menu.task_service.toggle_task_completion(task.id)
        assert success is True

        # Verify the task is now incomplete
        updated_task = menu.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.completed is False

    def test_mark_nonexistent_task_complete(self):
        """Test attempting to mark a non-existent task as complete."""
        menu = TodoMenu()

        # Try to toggle completion for a non-existent task
        success = menu.task_service.toggle_task_completion(999)
        assert success is False

    def test_update_task_integration(self):
        """Test updating tasks through the CLI interface."""
        menu = TodoMenu()

        # Add a task
        original_task = menu.task_service.add_task("Original Title", "Original Description")
        assert original_task.title == "Original Title"
        assert original_task.description == "Original Description"

        # Update the task
        success = menu.task_service.update_task(original_task.id, "Updated Title", "Updated Description")
        assert success is True

        # Verify the task was updated
        updated_task = menu.task_service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_title_only_integration(self):
        """Test updating only the title of a task through the CLI interface."""
        menu = TodoMenu()

        # Add a task
        original_task = menu.task_service.add_task("Original Title", "Original Description")
        assert original_task.title == "Original Title"
        assert original_task.description == "Original Description"

        # Update only the title
        success = menu.task_service.update_task(original_task.id, "New Title")
        assert success is True

        # Verify only the title was updated
        updated_task = menu.task_service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_nonexistent_task_integration(self):
        """Test attempting to update a non-existent task."""
        menu = TodoMenu()

        # Try to update a non-existent task
        success = menu.task_service.update_task(999, "New Title", "New Description")
        assert success is False

    def test_delete_task_integration(self):
        """Test deleting tasks through the CLI interface."""
        menu = TodoMenu()

        # Add a task
        original_task = menu.task_service.add_task("Task to Delete", "Description to Delete")
        assert len(menu.task_service.get_all_tasks()) == 1

        # Delete the task
        success = menu.task_service.delete_task(original_task.id)
        assert success is True

        # Verify the task is gone
        assert len(menu.task_service.get_all_tasks()) == 0
        assert menu.task_service.get_task_by_id(original_task.id) is None

    def test_delete_nonexistent_task_integration(self):
        """Test attempting to delete a non-existent task."""
        menu = TodoMenu()

        # Try to delete a non-existent task
        success = menu.task_service.delete_task(999)
        assert success is False

    def test_delete_task_then_add_new_integration(self):
        """Test deleting a task and then adding a new one."""
        menu = TodoMenu()

        # Add tasks
        task1 = menu.task_service.add_task("Task 1", "Description 1")
        task2 = menu.task_service.add_task("Task 2", "Description 2")
        assert len(menu.task_service.get_all_tasks()) == 2

        # Delete task1
        success = menu.task_service.delete_task(task1.id)
        assert success is True
        assert len(menu.task_service.get_all_tasks()) == 1

        # Add a new task
        task3 = menu.task_service.add_task("Task 3", "Description 3")
        assert len(menu.task_service.get_all_tasks()) == 2

        # Verify tasks
        all_tasks = menu.task_service.get_all_tasks()
        task_ids = [task.id for task in all_tasks]
        assert task2.id in task_ids
        assert task3.id in task_ids
        assert task1.id not in task_ids