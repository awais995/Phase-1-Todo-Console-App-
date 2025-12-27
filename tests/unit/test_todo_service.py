"""
Unit tests for TodoService.
Tests for User Story 1: Add Todo Items and other functionality.
"""

import pytest
from src.services.todo_service import TodoService


def test_add_todo_success():
    """Test adding a todo item successfully."""
    service = TodoService()

    todo_id = service.add_todo("Test title", "Test description")

    assert todo_id == 1
    todos = service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].id == 1
    assert todos[0].title == "Test title"
    assert todos[0].description == "Test description"
    assert todos[0].completed is False


def test_add_todo_optional_description():
    """Test adding a todo item with optional description."""
    service = TodoService()

    todo_id = service.add_todo("Test title")

    assert todo_id == 1
    todos = service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test title"
    assert todos[0].description == ""


def test_add_todo_empty_title_validation():
    """Test that add_todo raises ValueError for empty title."""
    service = TodoService()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.add_todo("")


def test_add_todo_whitespace_title_validation():
    """Test that add_todo raises ValueError for whitespace-only title."""
    service = TodoService()

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.add_todo("   ")


def test_get_all_todos_empty():
    """Test getting all todos when the list is empty."""
    service = TodoService()

    todos = service.get_all_todos()

    assert len(todos) == 0


def test_get_all_todos_with_items():
    """Test getting all todos when the list has items."""
    service = TodoService()
    service.add_todo("Title 1", "Desc 1")
    service.add_todo("Title 2", "Desc 2")

    todos = service.get_all_todos()

    assert len(todos) == 2
    assert todos[0].title == "Title 1"
    assert todos[1].title == "Title 2"


def test_get_todo_by_id_found():
    """Test getting a todo by ID when it exists."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Test description")

    todo = service.get_todo_by_id(todo_id)

    assert todo is not None
    assert todo.id == todo_id
    assert todo.title == "Test title"


def test_get_todo_by_id_not_found():
    """Test getting a todo by ID when it doesn't exist."""
    service = TodoService()
    service.add_todo("Test title", "Test description")

    todo = service.get_todo_by_id(999)

    assert todo is None


def test_complete_todo_success():
    """Test completing a todo successfully."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Test description")

    success = service.complete_todo(todo_id)

    assert success is True
    todo = service.get_todo_by_id(todo_id)
    assert todo is not None
    assert todo.completed is True


def test_complete_todo_not_found():
    """Test completing a todo that doesn't exist."""
    service = TodoService()
    service.add_todo("Test title", "Test description")

    success = service.complete_todo(999)

    assert success is False


def test_delete_todo_success():
    """Test deleting a todo successfully."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Test description")

    success = service.delete_todo(todo_id)

    assert success is True
    todos = service.get_all_todos()
    assert len(todos) == 0


def test_delete_todo_not_found():
    """Test deleting a todo that doesn't exist."""
    service = TodoService()
    service.add_todo("Test title", "Test description")

    success = service.delete_todo(999)

    assert success is False
    todos = service.get_all_todos()
    assert len(todos) == 1


def test_update_todo_title():
    """Test updating a todo's title."""
    service = TodoService()
    todo_id = service.add_todo("Original title", "Original description")

    success = service.update_todo(todo_id, title="New title")

    assert success is True
    todo = service.get_todo_by_id(todo_id)
    assert todo is not None
    assert todo.title == "New title"


def test_update_todo_description():
    """Test updating a todo's description."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Original description")

    success = service.update_todo(todo_id, description="New description")

    assert success is True
    todo = service.get_todo_by_id(todo_id)
    assert todo is not None
    assert todo.description == "New description"


def test_update_todo_completed():
    """Test updating a todo's completion status."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Test description")

    success = service.update_todo(todo_id, completed=True)

    assert success is True
    todo = service.get_todo_by_id(todo_id)
    assert todo is not None
    assert todo.completed is True


def test_update_todo_not_found():
    """Test updating a todo that doesn't exist."""
    service = TodoService()
    service.add_todo("Test title", "Test description")

    success = service.update_todo(999, title="New title")

    assert success is False


def test_update_todo_empty_title_validation():
    """Test that update_todo raises ValueError for empty title."""
    service = TodoService()
    todo_id = service.add_todo("Test title", "Test description")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        service.update_todo(todo_id, title="")