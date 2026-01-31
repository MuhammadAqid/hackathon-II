"""Unit tests for User Story 2: Update and Delete Todos."""

import pytest
from src.todo_app.application.services import TodoService
from src.todo_app.application.exceptions import TodoNotFoundError, InvalidTodoError


def test_todo_service_update_todo():
    """Test updating a todo via the service."""
    service = TodoService()
    original_todo = service.add_todo("Original title")

    updated_todo = service.update_todo(original_todo.id, title="Updated title", completed=True)

    assert updated_todo.id == original_todo.id
    assert updated_todo.title == "Updated title"
    assert updated_todo.completed is True


def test_todo_service_update_todo_partial():
    """Test partially updating a todo via the service."""
    service = TodoService()
    original_todo = service.add_todo("Original title")

    updated_todo = service.update_todo(original_todo.id, title="Updated title")

    assert updated_todo.id == original_todo.id
    assert updated_todo.title == "Updated title"
    assert updated_todo.completed is False  # Should remain unchanged


def test_todo_service_update_todo_invalid_title():
    """Test updating a todo with invalid title raises InvalidTodoError."""
    service = TodoService()
    original_todo = service.add_todo("Original title")

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.update_todo(original_todo.id, title="")


def test_todo_service_update_todo_nonexistent():
    """Test updating a non-existent todo raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.update_todo(999, title="Updated title")


def test_todo_service_delete_todo():
    """Test deleting a todo via the service."""
    service = TodoService()
    original_todo = service.add_todo("Test todo")

    result = service.delete_todo(original_todo.id)

    assert result is True
    # Verify the todo is gone
    with pytest.raises(TodoNotFoundError):
        service.get_todo(original_todo.id)


def test_todo_service_delete_nonexistent_todo():
    """Test deleting a non-existent todo returns False."""
    service = TodoService()

    result = service.delete_todo(999)

    assert result is False