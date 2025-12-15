#!/usr/bin/env python3
"""
Phase 1: Console Todo Application
Simple text-based todo application for managing tasks through a command-line interface.
"""


class TaskManager:
    """Manages tasks with CRUD operations using in-memory storage."""

    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> dict:
        """Add a new task with a title and optional description.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The created task dictionary
        """
        task = {
            "id": self.next_id,
            "title": title,
            "description": description,
            "done": False
        }
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> list[dict]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> dict | None:
        """Get a task by its ID.

        Args:
            task_id: The task ID to find

        Returns:
            The task dictionary or None if not found
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str | None = None,
                   description: str | None = None) -> bool:
        """Update a task's title and/or description.

        Args:
            task_id: The task ID to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if task was updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            task["title"] = title
        if description is not None:
            task["description"] = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if task was deleted, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self.tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """Toggle a task's completion status.

        Args:
            task_id: The task ID to toggle

        Returns:
            True if task was toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task["done"] = not task["done"]
        return True


def display_menu():
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("TODO CONSOLE APPLICATION")
    print("=" * 40)
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete/Incomplete Task")
    print("6. Exit")
    print("=" * 40)


def display_tasks(tasks: list[dict]):
    """Display all tasks in a formatted list.

    Args:
        tasks: List of task dictionaries
    """
    if not tasks:
        print("\nNo tasks found. Your todo list is empty!")
        return

    print(f"\n{'ID':<5} {'Status':<10} {'Title'}")
    print("-" * 60)
    for task in tasks:
        status = "[V]" if task["done"] else "[X]"
        print(f"{task['id']:<5} {status:<10} {task['title']}")


def add_task_ui(manager: TaskManager):
    """UI for adding a new task."""
    print("\n--- Add New Task ---")

    title = input("Enter task title (required): ").strip()
    if not title:
        print("Error: Task title cannot be empty!")
        return

    description = input("Enter task description (optional): ").strip()

    task = manager.add_task(title, description)
    print(f"\nSuccess! Task #{task['id']} '{task['title']}' has been added.")


def view_tasks_ui(manager: TaskManager):
    """UI for viewing all tasks."""
    print("\n--- Task List ---")
    tasks = manager.get_all_tasks()
    display_tasks(tasks)


def update_task_ui(manager: TaskManager):
    """UI for updating a task."""
    print("\n--- Update Task ---")

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Error: Invalid task ID! Please enter a number.")
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} does not exist!")
        return

    print(f"\nCurrent title: {task['title']}")
    print(f"Current description: {task['description']}")

    new_title = input("\nEnter new title (press Enter to keep current): ").strip()
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    # Only update if user provided new values
    title_to_update = new_title if new_title else None
    description_to_update = new_description if new_description else None

    # Validate that title is not empty if user wants to change it
    if title_to_update is not None and not title_to_update:
        print("Error: Task title cannot be empty!")
        return

    # Only update if at least one field is being changed
    if title_to_update is None and description_to_update is None:
        print("No changes made.")
        return

    manager.update_task(task_id, title_to_update, description_to_update)
    print(f"\nSuccess! Task #{task_id} has been updated.")


def delete_task_ui(manager: TaskManager):
    """UI for deleting a task."""
    print("\n--- Delete Task ---")

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Error: Invalid task ID! Please enter a number.")
        return

    if manager.delete_task(task_id):
        print(f"\nSuccess! Task #{task_id} has been deleted.")
    else:
        print(f"Error: Task with ID {task_id} does not exist!")


def toggle_task_status_ui(manager: TaskManager):
    """UI for toggling task completion status."""
    print("\n--- Toggle Task Status ---")

    try:
        task_id = int(input("Enter task ID to toggle status: "))
    except ValueError:
        print("Error: Invalid task ID! Please enter a number.")
        return

    task = manager.get_task_by_id(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} does not exist!")
        return

    if manager.toggle_task_status(task_id):
        new_status = "complete" if task["done"] else "incomplete"
        print(f"\nSuccess! Task #{task_id} marked as {new_status}.")


def main():
    """Main application loop."""
    manager = TaskManager()

    print("Welcome to the Todo Console Application!")

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        match choice:
            case "1":
                add_task_ui(manager)
            case "2":
                view_tasks_ui(manager)
            case "3":
                update_task_ui(manager)
            case "4":
                delete_task_ui(manager)
            case "5":
                toggle_task_status_ui(manager)
            case "6":
                print("\nThank you for using Todo Console Application. Goodbye!")
                break
            case _:
                print("\nError: Invalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
