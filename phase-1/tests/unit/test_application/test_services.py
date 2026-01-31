"""Unit tests for TodoService in the application layer."""

import pytest
from src.todo_app.application.services import TodoService
from src.todo_app.domain.repository import InMemoryTodoRepository
from src.todo_app.application.exceptions import TodoNotFoundError, InvalidTodoError


def test_todo_service_add_todo():
    """Test adding a todo via the service."""
    service = TodoService()
    title = "Test todo"

    todo = service.add_todo(title)

    assert todo.title == title
    assert todo.completed is False
    assert todo.id is not None


def test_todo_service_add_todo_with_empty_title():
    """Test adding a todo with empty title raises InvalidTodoError."""
    service = TodoService()

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.add_todo("")


def test_todo_service_add_todo_with_whitespace_only_title():
    """Test adding a todo with whitespace-only title raises InvalidTodoError."""
    service = TodoService()

    with pytest.raises(InvalidTodoError, match="Todo title cannot be empty or whitespace-only"):
        service.add_todo("   ")


def test_todo_service_list_todos():
    """Test listing todos via the service."""
    service = TodoService()
    service.add_todo("Test todo 1")
    service.add_todo("Test todo 2")

    todos = service.list_todos()

    assert len(todos) == 2
    titles = [todo.title for todo in todos]
    assert "Test todo 1" in titles
    assert "Test todo 2" in titles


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
    # Manually set as complete
    original_todo.completed = True

    incomplete_todo = service.mark_incomplete(original_todo.id)

    assert incomplete_todo.id == original_todo.id
    assert incomplete_todo.completed is False


def test_todo_service_mark_incomplete_nonexistent():
    """Test marking a non-existent todo as incomplete raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.mark_incomplete(999)


def test_todo_service_get_todo():
    """Test getting a todo by ID via the service."""
    service = TodoService()
    original_todo = service.add_todo("Test todo")

    retrieved_todo = service.get_todo(original_todo.id)

    assert retrieved_todo.id == original_todo.id
    assert retrieved_todo.title == original_todo.title
    assert retrieved_todo.completed == original_todo.completed


def test_todo_service_get_todo_nonexistent():
    """Test getting a non-existent todo raises TodoNotFoundError."""
    service = TodoService()

    with pytest.raises(TodoNotFoundError):
        service.get_todo(999)