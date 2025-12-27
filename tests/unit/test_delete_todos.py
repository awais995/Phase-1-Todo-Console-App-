"""
Unit tests for deleting todo items functionality.
Tests for User Story 4: Delete Todo Items.
"""

import pytest
from src.services.todo_service import TodoService


def test_delete_todo_success():
    """Test deleting a todo item successfully."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")

    result = service.delete_todo(todo_id)

    assert result is True
    todos = service.get_all_todos()
    assert len(todos) == 0


def test_delete_todo_not_found():
    """Test deleting a todo that doesn't exist."""
    service = TodoService()
    service.add_todo("Test todo", "Description")

    result = service.delete_todo(999)

    assert result is False
    todos = service.get_all_todos()
    assert len(todos) == 1  # Original todo should still be there


def test_delete_todo_then_try_to_complete():
    """Test that a deleted todo cannot be completed."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")

    # Delete the todo
    service.delete_todo(todo_id)

    # Try to complete the deleted todo
    result = service.complete_todo(todo_id)

    assert result is False


def test_delete_todo_then_try_to_get():
    """Test that a deleted todo cannot be retrieved."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")

    # Delete the todo
    service.delete_todo(todo_id)

    # Try to get the deleted todo
    todo = service.get_todo_by_id(todo_id)

    assert todo is None


def test_delete_todo_then_view():
    """Test that deleted todos don't appear when viewing all todos."""
    service = TodoService()
    id1 = service.add_todo("Todo 1", "Description 1")
    id2 = service.add_todo("Todo 2", "Description 2")
    id3 = service.add_todo("Todo 3", "Description 3")

    # Delete the second todo
    service.delete_todo(id2)

    todos = service.get_all_todos()

    assert len(todos) == 2
    todo_ids = [t.id for t in todos]
    assert id1 in todo_ids
    assert id2 not in todo_ids  # Should not be in the list
    assert id3 in todo_ids


def test_error_handling_with_invalid_ids():
    """Test error handling when attempting to delete a todo with an invalid ID."""
    service = TodoService()
    service.add_todo("Test todo", "Description")

    # Use negative ID (invalid)
    result = service.delete_todo(-1)
    assert result is False

    # Use zero ID (invalid)
    result = service.delete_todo(0)
    assert result is False