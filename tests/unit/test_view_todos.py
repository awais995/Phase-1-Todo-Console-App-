"""
Unit tests for viewing todo items functionality.
Tests for User Story 2: View Todo Items.
"""

from src.services.todo_service import TodoService


def test_get_all_todos_empty_list():
    """Test getting all todos when the list is empty."""
    service = TodoService()

    todos = service.get_all_todos()

    assert len(todos) == 0


def test_get_all_todos_with_items():
    """Test getting all todos when the list has items."""
    service = TodoService()
    service.add_todo("First todo", "Description for first")
    service.add_todo("Second todo", "Description for second")

    todos = service.get_all_todos()

    assert len(todos) == 2
    assert todos[0].title == "First todo"
    assert todos[0].description == "Description for first"
    assert todos[0].completed is False
    assert todos[1].title == "Second todo"
    assert todos[1].description == "Description for second"
    assert todos[1].completed is False


def test_get_all_todos_after_modifications():
    """Test getting all todos after adding, completing, and deleting some items."""
    service = TodoService()

    # Add some items
    id1 = service.add_todo("Todo 1", "Description 1")
    id2 = service.add_todo("Todo 2", "Description 2")
    service.add_todo("Todo 3", "Description 3")

    # Complete one item
    service.complete_todo(id1)

    # Delete one item
    service.delete_todo(id2)

    todos = service.get_all_todos()

    assert len(todos) == 2
    # Check that the completed item is still there and marked as completed
    completed_item = next((t for t in todos if t.id == id1), None)
    assert completed_item is not None
    assert completed_item.completed is True
    assert completed_item.title == "Todo 1"

    # Check that the deleted item is not in the list
    deleted_item = next((t for t in todos if t.id == id2), None)
    assert deleted_item is None