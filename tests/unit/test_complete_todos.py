"""
Unit tests for completing todo items functionality.
Tests for User Story 3: Complete Todo Items.
"""

import pytest
from src.services.todo_service import TodoService


def test_complete_todo_success():
    """Test completing a todo item successfully."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")

    result = service.complete_todo(todo_id)

    assert result is True
    completed_todo = service.get_todo_by_id(todo_id)
    assert completed_todo is not None
    assert completed_todo.completed is True


def test_complete_todo_not_found():
    """Test completing a todo that doesn't exist."""
    service = TodoService()
    service.add_todo("Test todo", "Description")

    result = service.complete_todo(999)

    assert result is False


def test_complete_already_completed_todo():
    """Test completing a todo that is already completed."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")
    service.complete_todo(todo_id)  # Mark as complete first

    # Try to complete again
    result = service.complete_todo(todo_id)

    assert result is True  # Should still return True
    completed_todo = service.get_todo_by_id(todo_id)
    assert completed_todo is not None
    assert completed_todo.completed is True  # Should still be completed


def test_complete_todo_then_view():
    """Test that completed todos are properly displayed when viewing all todos."""
    service = TodoService()
    todo_id = service.add_todo("Test todo", "Description")

    service.complete_todo(todo_id)
    todos = service.get_all_todos()

    assert len(todos) == 1
    assert todos[0].id == todo_id
    assert todos[0].completed is True


def test_error_handling_with_invalid_ids():
    """Test error handling when attempting to complete a todo with an invalid ID."""
    service = TodoService()
    service.add_todo("Test todo", "Description")

    # Use negative ID (invalid)
    result = service.complete_todo(-1)
    assert result is False

    # Use zero ID (invalid)
    result = service.complete_todo(0)
    assert result is False