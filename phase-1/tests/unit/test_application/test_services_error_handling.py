"""Unit tests for error handling in TodoService."""


import pytest
from src.todo_app.application.services import TodoService
from src.todo_app.application.exceptions import TodoNotFoundError, InvalidTodoError


def test_todo_service_add_todo_with_empty_title():
    """Test that adding a todo with empty title raises InvalidTodoError."""
    service = TodoService()

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.add_todo("")


def test_todo_service_add_todo_with_whitespace_only_title():
    """Test that adding a todo with whitespace-only title raises InvalidTodoError."""
    service = TodoService()

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.add_todo("   ")


def test_todo_service_update_todo_with_invalid_id():
    """Test that updating a non-existent todo raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.update_todo(999, title="New title")


def test_todo_service_update_todo_with_empty_title():
    """Test that updating a todo with empty title raises InvalidTodoError."""
    service = TodoService()
    original_todo = service.add_todo("Original title")

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.update_todo(original_todo.id, title="")


def test_todo_service_get_todo_with_invalid_id():
    """Test that getting a non-existent todo raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.get_todo(999)


def test_todo_service_mark_complete_with_invalid_id():
    """Test that marking a non-existent todo as complete raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.mark_complete(999)


def test_todo_service_mark_incomplete_with_invalid_id():
    """Test that marking a non-existent todo as incomplete raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.mark_incomplete(999)