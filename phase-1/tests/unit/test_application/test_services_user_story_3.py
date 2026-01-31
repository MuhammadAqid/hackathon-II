"""Unit tests for User Story 3: Mark Todos Complete/Incomplete."""


import pytest
from src.todo_app.application.services import TodoService
from src.todo_app.application.exceptions import TodoNotFoundError


def test_todo_service_mark_complete():
    """Test marking a todo as complete via the service."""
    service = TodoService()
    original_todo = service.add_todo("Test todo")
    assert original_todo.completed is False

    completed_todo = service.mark_complete(original_todo.id)

    assert completed_todo.id == original_todo.id
    assert completed_todo.completed is True


def test_todo_service_mark_complete_nonexistent():
    """Test marking a non-existent todo as complete raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.mark_complete(999)


def test_todo_service_mark_incomplete():
    """Test marking a todo as incomplete via the service."""
    service = TodoService()
    original_todo = service.add_todo("Test todo")
    # Manually set as complete first
    original_todo.completed = True
    assert original_todo.completed is True

    incomplete_todo = service.mark_incomplete(original_todo.id)

    assert incomplete_todo.id == original_todo.id
    assert incomplete_todo.completed is False


def test_todo_service_mark_incomplete_nonexistent():
    """Test marking a non-existent todo as incomplete raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.mark_incomplete(999)


def test_todo_service_toggle_completion_state():
    """Test toggling a todo's completion state."""
    service = TodoService()
    original_todo = service.add_todo("Test todo")
    assert original_todo.completed is False

    # Mark as complete
    completed_todo = service.mark_complete(original_todo.id)
    assert completed_todo.completed is True

    # Mark as incomplete again
    incomplete_todo = service.mark_incomplete(completed_todo.id)
    assert incomplete_todo.completed is False