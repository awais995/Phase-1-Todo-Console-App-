"""
Integration tests for the CLI application flow.
Tests the complete user interaction flow.
"""

from src.services.todo_service import TodoService
from src.cli.main import TodoApp


def test_complete_user_flow():
    """Test a complete user flow: add, view, complete, delete todos."""
    service = TodoService()

    # Add some todos
    id1 = service.add_todo("Buy groceries", "Milk, bread, eggs")
    id2 = service.add_todo("Finish report", "Complete by EOD")

    # Verify they were added
    todos = service.get_all_todos()
    assert len(todos) == 2

    # Complete one todo
    result = service.complete_todo(id1)
    assert result is True

    # Verify completion
    completed_todo = service.get_todo_by_id(id1)
    assert completed_todo is not None
    assert completed_todo.completed is True

    # Delete the other todo
    result = service.delete_todo(id2)
    assert result is True

    # Verify deletion
    todos = service.get_all_todos()
    assert len(todos) == 1
    assert todos[0].id == id1
    assert todos[0].completed is True


def test_error_handling():
    """Test error handling for invalid operations."""
    service = TodoService()

    # Try to complete a non-existent todo
    result = service.complete_todo(999)
    assert result is False

    # Try to delete a non-existent todo
    result = service.delete_todo(999)
    assert result is False

    # Try to get a non-existent todo
    todo = service.get_todo_by_id(999)
    assert todo is None


def test_todo_app_initialization():
    """Test that the TodoApp initializes correctly."""
    app = TodoApp()

    assert app.service is not None
    assert app.running is True


def test_empty_todo_list_behavior():
    """Test behavior when todo list is empty."""
    service = TodoService()

    # Get all todos when list is empty
    todos = service.get_all_todos()
    assert len(todos) == 0

    # Try to get a specific todo when list is empty
    todo = service.get_todo_by_id(1)
    assert todo is None