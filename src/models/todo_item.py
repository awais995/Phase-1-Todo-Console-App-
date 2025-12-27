"""
Data models for the console todo application.
Contains TodoItem and TodoList classes as specified in the data model.
"""

from typing import List, Optional


class TodoItem:
    """
    Represents a single todo item with all required attributes.
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a TodoItem.

        Args:
            id: Unique sequential identifier assigned when the item is created
            title: Required title of the todo item (non-empty validation required)
            description: Optional description of the todo item (can be empty)
            completed: Status indicator showing if the item is completed (default: false)
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.completed = completed

    def __repr__(self):
        return f"TodoItem(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def __eq__(self, other):
        if not isinstance(other, TodoItem):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed)


class TodoList:
    """
    Collection container for TodoItem objects stored in memory during application runtime.
    """

    def __init__(self):
        """
        Initialize an empty TodoList with a counter for assigning IDs.
        """
        self.items: List[TodoItem] = []
        self.next_id = 1

    def add_item(self, title: str, description: str = "") -> int:
        """
        Add a new TodoItem to the collection.

        Args:
            title: Required title of the todo item
            description: Optional description of the todo item

        Returns:
            Integer ID of the newly created todo item

        Raises:
            ValueError: If title is empty after stripping whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        new_item = TodoItem(id=self.next_id, title=title, description=description, completed=False)
        self.items.append(new_item)
        item_id = self.next_id
        self.next_id += 1
        return item_id

    def get_all_items(self) -> List[TodoItem]:
        """
        Retrieve all TodoItems in the collection.

        Returns:
            List of all TodoItem objects in the system
        """
        return self.items.copy()

    def get_item_by_id(self, item_id: int) -> Optional[TodoItem]:
        """
        Retrieve a specific TodoItem by its ID.

        Args:
            item_id: Integer ID of the requested todo item

        Returns:
            TodoItem object if found, None if not found
        """
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def update_item(self, item_id: int, title: str = None, description: str = None, completed: bool = None) -> bool:
        """
        Update a specific TodoItem by its ID.

        Args:
            item_id: Integer ID of the todo item to update
            title: New title (optional)
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or contain only whitespace")
            item.title = title.strip()

        if description is not None:
            item.description = description.strip() if description else ""

        if completed is not None:
            item.completed = completed

        return True

    def delete_item(self, item_id: int) -> bool:
        """
        Remove a specific TodoItem from the collection by its ID.

        Args:
            item_id: Integer ID of the todo item to delete

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False

        self.items.remove(item)
        return True

    def complete_item(self, item_id: int) -> bool:
        """
        Mark a specific TodoItem as complete by its ID.

        Args:
            item_id: Integer ID of the todo item to mark as complete

        Returns:
            Boolean indicating success (true) or failure (false) if ID doesn't exist
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False

        item.completed = True
        return True