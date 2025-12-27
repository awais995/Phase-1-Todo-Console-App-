"""
Service layer for the console todo application.
Contains business logic for todo operations as specified in the contracts.
"""

from typing import List, Optional

# Import models using relative path
import sys
import os
# Add project root to Python path to allow imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from models.todo_item import TodoItem, TodoList


class TodoService:
    """
    Business logic for todo operations.
    Implements the service contracts defined in the specification.
    """

    def __init__(self):
        """
        Initialize the TodoService with an in-memory TodoList.
        """
        self.todo_list = TodoList()

    def add_todo(self, title: str, description: str = "") -> int:
        """
        Add a new todo item to the list.

        Args:
            title: Non-empty string representing the todo title
            description: Optional string representing additional details about the todo

        Returns:
            Integer ID of the newly created todo item

        Raises:
            ValueError: If title is empty after stripping whitespace
        """
        return self.todo_list.add_item(title, description)

    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items in the system.

        Returns:
            List of all TodoItem objects in the system
        """
        return self.todo_list.get_all_items()

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by its ID.

        Args:
            todo_id: Integer ID of the requested todo item

        Returns:
            TodoItem object if found, None if not found
        """
        return self.todo_list.get_item_by_id(todo_id)

    def complete_todo(self, todo_id: int) -> bool:
        """
        Mark a todo item as complete.

        Args:
            todo_id: Integer ID of the todo item to mark as complete

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        return self.todo_list.complete_item(todo_id)

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item.

        Args:
            todo_id: Integer ID of the todo item to delete

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        return self.todo_list.delete_item(todo_id)

    def update_todo(self, todo_id: int, title: str = None, description: str = None, completed: bool = None) -> bool:
        """
        Update a todo item.

        Args:
            todo_id: Integer ID of the todo item to update
            title: New title (optional)
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        return self.todo_list.update_item(todo_id, title, description, completed)