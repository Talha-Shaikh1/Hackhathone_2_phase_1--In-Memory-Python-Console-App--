"""
Menu interface for the Todo Console Application.
"""
from typing import Optional
from src.services.task_service import TaskService


class TodoMenu:
    """
    Provides the command-line interface for the todo application.
    """

    def __init__(self):
        """Initialize the menu with a task service."""
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("           TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        try:
            choice = input("Choose an option (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return "6"  # Return exit option

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        # Validate title
        if not title:
            print("Error: Title cannot be empty. Task not added.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:
            description = None

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- View Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks available.")
            return

        print(f"Total tasks: {len(tasks)}")
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            print(f"ID: {task.id} | {status} {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            print()

    def update_task(self):
        """Handle updating an existing task."""
        print("\n--- Update Task ---")

        # Get task ID
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Check if task exists
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {existing_task.title}")
        if existing_task.description:
            print(f"Current description: {existing_task.description}")

        # Get new title (or keep existing)
        new_title_input = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        # Get new description (or keep existing)
        new_desc_input = input(f"Enter new description (current: '{existing_task.description}', press Enter to keep current): ").strip()
        new_description = new_desc_input if new_desc_input != '' else None

        # Update task
        success = self.task_service.update_task(task_id, new_title, new_description)
        if success:
            print("Task updated successfully.")
        else:
            print("Error: Failed to update task.")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        # Get task ID
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Confirm deletion
        existing_task = self.task_service.get_task_by_id(task_id)
        if not existing_task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{existing_task.title}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print("Task deleted successfully.")
            else:
                print("Error: Failed to delete task.")
        else:
            print("Deletion cancelled.")

    def toggle_task_completion(self):
        """Handle toggling task completion status."""
        print("\n--- Mark Task Complete/Incomplete ---")

        # Get task ID
        try:
            task_id_input = input("Enter task ID to toggle: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Toggle completion
        success = self.task_service.toggle_task_completion(task_id)
        if success:
            task = self.task_service.get_task_by_id(task_id)
            status = "completed" if task.completed else "incomplete"
            print(f"Task {task_id} marked as {status}.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def run(self):
        """Run the main application loop."""
        print("Todo Console Application started.")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_completion()
            elif choice == "6":
                print("\nThank you for using the Todo Console Application!")
                break
            else:
                print("\nInvalid option. Please choose 1-6.")

            # Pause to let user see results before showing menu again
            input("\nPress Enter to continue...")