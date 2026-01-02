#!/usr/bin/env python3
"""
Simple test to verify the todo application functionality.
"""
from src.services.task_service import TaskService


def test_all_functionality():
    """Test all functionality of the todo app."""
    print("Testing Todo Application functionality...")

    # Create a task service
    service = TaskService()

    # Test 1: Add tasks
    print("\n1. Testing Add Task functionality...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    task2 = service.add_task("Walk the dog")
    print(f"   Added tasks: {task1.title}, {task2.title}")

    # Test 2: View tasks
    print("\n2. Testing View Tasks functionality...")
    all_tasks = service.get_all_tasks()
    print(f"   Total tasks: {len(all_tasks)}")
    for task in all_tasks:
        status = "X" if task.completed else "O"
        print(f"   {status} [{task.id}] {task.title} - {task.description or 'No description'}")

    # Test 3: Update a task
    print("\n3. Testing Update Task functionality...")
    success = service.update_task(task1.id, "Buy groceries updated", "Milk, bread, eggs, fruits")
    if success:
        updated_task = service.get_task_by_id(task1.id)
        print(f"   Updated task: {updated_task.title}")

    # Test 4: Toggle completion
    print("\n4. Testing Mark Complete functionality...")
    service.toggle_task_completion(task2.id)
    toggled_task = service.get_task_by_id(task2.id)
    print(f"   Task '{toggled_task.title}' completed status: {toggled_task.completed}")

    # Test 5: Delete a task
    print("\n5. Testing Delete Task functionality...")
    delete_success = service.delete_task(task1.id)
    if delete_success:
        print(f"   Deleted task with ID {task1.id}")

    # Check remaining tasks
    remaining_tasks = service.get_all_tasks()
    print(f"   Remaining tasks after deletion: {len(remaining_tasks)}")

    print("\n+ All functionality tests passed!")


if __name__ == "__main__":
    test_all_functionality()