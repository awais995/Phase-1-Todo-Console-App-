"""
Unit tests for TodoItem and TodoList models.
Tests for User Story 1: Add Todo Items.
"""

import pytest
from src.models.todo_item import TodoItem, TodoList


def test_todo_item_creation():
    """Test creating a TodoItem with valid data."""
    item = TodoItem(id=1, title="Test title", description="Test description", completed=False)

    assert item.id == 1
    assert item.title == "Test title"
    assert item.description == "Test description"
    assert item.completed is False


def test_todo_item_creation_defaults():
    """Test creating a TodoItem with default values."""
    item = TodoItem(id=1, title="Test title")

    assert item.id == 1
    assert item.title == "Test title"
    assert item.description == ""
    assert item.completed is False


def test_todo_item_empty_title_validation():
    """Test that TodoItem raises ValueError for empty title."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        TodoItem(id=1, title="")


def test_todo_item_whitespace_title_validation():
    """Test that TodoItem raises ValueError for whitespace-only title."""
    with pytest.raises(ValueError, match="Title cannot be empty"):
        TodoItem(id=1, title="   ")


def test_todo_item_repr():
    """Test the string representation of TodoItem."""
    item = TodoItem(id=1, title="Test", description="Desc", completed=True)
    repr_str = repr(item)

    assert "TodoItem" in repr_str
    assert "id=1" in repr_str
    assert "title='Test'" in repr_str
    assert "description='Desc'" in repr_str
    assert "completed=True" in repr_str


def test_todo_item_equality():
    """Test equality comparison between TodoItems."""
    item1 = TodoItem(id=1, title="Test", description="Desc", completed=True)
    item2 = TodoItem(id=1, title="Test", description="Desc", completed=True)
    item3 = TodoItem(id=2, title="Test", description="Desc", completed=True)

    assert item1 == item2
    assert item1 != item3


def test_todo_list_initialization():
    """Test that TodoList initializes with empty items and ID counter."""
    todo_list = TodoList()

    assert len(todo_list.items) == 0
    assert todo_list.next_id == 1


def test_todo_list_add_item():
    """Test adding an item to TodoList."""
    todo_list = TodoList()

    item_id = todo_list.add_item("Test title", "Test description")

    assert item_id == 1
    assert len(todo_list.items) == 1
    assert todo_list.items[0].id == 1
    assert todo_list.items[0].title == "Test title"
    assert todo_list.items[0].description == "Test description"
    assert todo_list.items[0].completed is False
    assert todo_list.next_id == 2


def test_todo_list_add_item_optional_description():
    """Test adding an item to TodoList with optional description."""
    todo_list = TodoList()

    item_id = todo_list.add_item("Test title")

    assert item_id == 1
    assert len(todo_list.items) == 1
    assert todo_list.items[0].title == "Test title"
    assert todo_list.items[0].description == ""


def test_todo_list_add_item_empty_title_validation():
    """Test that TodoList raises ValueError for empty title."""
    todo_list = TodoList()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        todo_list.add_item("")


def test_todo_list_add_item_whitespace_title_validation():
    """Test that TodoList raises ValueError for whitespace-only title."""
    todo_list = TodoList()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        todo_list.add_item("   ")


def test_todo_list_get_all_items():
    """Test getting all items from TodoList."""
    todo_list = TodoList()
    todo_list.add_item("Title 1", "Desc 1")
    todo_list.add_item("Title 2", "Desc 2")

    items = todo_list.get_all_items()

    assert len(items) == 2
    # Verify it returns a copy, not the original list
    assert items is not todo_list.items


def test_todo_list_get_item_by_id_found():
    """Test getting an item by ID when it exists."""
    todo_list = TodoList()
    item_id = todo_list.add_item("Test title", "Test description")

    item = todo_list.get_item_by_id(item_id)

    assert item is not None
    assert item.id == item_id
    assert item.title == "Test title"


def test_todo_list_get_item_by_id_not_found():
    """Test getting an item by ID when it doesn't exist."""
    todo_list = TodoList()
    todo_list.add_item("Test title", "Test description")

    item = todo_list.get_item_by_id(999)

    assert item is None