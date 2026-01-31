"""Unit tests for InMemoryTodoRepository in the domain layer."""

import pytest
from src.todo_app.domain.models import Todo
from src.todo_app.domain.repository import InMemoryTodoRepository
from src.todo_app.application.exceptions import TodoNotFoundError


def test_repository_add_todo():
    """Test adding a todo to the repository."""
    repo = InMemoryTodoRepository()
    todo = Todo(id=None, title="Test todo")

    added_todo = repo.add(todo)

    assert added_todo.id == 1
    assert added_todo.title == "Test todo"
    assert added_todo.completed is False


def test_repository_get_by_id_existing():
    """Test retrieving an existing todo by ID."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Test todo")
    added_todo = repo.add(original_todo)

    retrieved_todo = repo.get_by_id(added_todo.id)

    assert retrieved_todo.id == added_todo.id
    assert retrieved_todo.title == added_todo.title
    assert retrieved_todo.completed == added_todo.completed


def test_repository_get_by_id_nonexistent():
    """Test retrieving a non-existent todo by ID raises TodoNotFoundError."""
    repo = InMemoryTodoRepository()

    with pytest.raises(TodoNotFoundError):
        repo.get_by_id(999)


def test_repository_get_all_empty():
    """Test getting all todos when repository is empty."""
    repo = InMemoryTodoRepository()

    todos = repo.get_all()

    assert len(todos) == 0


def test_repository_get_all_with_todos():
    """Test getting all todos when repository has todos."""
    repo = InMemoryTodoRepository()
    todo1 = Todo(id=None, title="Test todo 1")
    todo2 = Todo(id=None, title="Test todo 2")

    repo.add(todo1)
    repo.add(todo2)

    todos = repo.get_all()

    assert len(todos) == 2
    assert any(todo.title == "Test todo 1" for todo in todos)
    assert any(todo.title == "Test todo 2" for todo in todos)


def test_repository_update_existing_todo():
    """Test updating an existing todo."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Original title", completed=False)
    added_todo = repo.add(original_todo)

    updated_todo = repo.update(added_todo.id, title="Updated title", completed=True)

    assert updated_todo.id == added_todo.id
    assert updated_todo.title == "Updated title"
    assert updated_todo.completed is True


def test_repository_update_partial():
    """Test partially updating a todo (title only)."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Original title", completed=False)
    added_todo = repo.add(original_todo)

    updated_todo = repo.update(added_todo.id, title="Updated title")

    assert updated_todo.id == added_todo.id
    assert updated_todo.title == "Updated title"
    assert updated_todo.completed is False  # Should remain unchanged


def test_repository_update_nonexistent():
    """Test updating a non-existent todo raises TodoNotFoundError."""
    repo = InMemoryTodoRepository()

    with pytest.raises(TodoNotFoundError):
        repo.update(999, title="Updated title")


def test_repository_delete_existing():
    """Test deleting an existing todo."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Test todo")
    added_todo = repo.add(original_todo)

    result = repo.delete(added_todo.id)

    assert result is True
    assert len(repo.get_all()) == 0


def test_repository_delete_nonexistent():
    """Test deleting a non-existent todo returns False."""
    repo = InMemoryTodoRepository()

    result = repo.delete(999)

    assert result is False


def test_repository_mark_complete():
    """Test marking a todo as complete."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Test todo", completed=False)
    added_todo = repo.add(original_todo)

    completed_todo = repo.mark_complete(added_todo.id)

    assert completed_todo.id == added_todo.id
    assert completed_todo.completed is True


def test_repository_mark_complete_nonexistent():
    """Test marking a non-existent todo as complete raises TodoNotFoundError."""
    repo = InMemoryTodoRepository()

    with pytest.raises(TodoNotFoundError):
        repo.mark_complete(999)


def test_repository_mark_incomplete():
    """Test marking a todo as incomplete."""
    repo = InMemoryTodoRepository()
    original_todo = Todo(id=None, title="Test todo", completed=True)
    added_todo = repo.add(original_todo)

    incomplete_todo = repo.mark_incomplete(added_todo.id)

    assert incomplete_todo.id == added_todo.id
    assert incomplete_todo.completed is False


def test_repository_mark_incomplete_nonexistent():
    """Test marking a non-existent todo as incomplete raises TodoNotFoundError."""
    repo = InMemoryTodoRepository()

    with pytest.raises(TodoNotFoundError):
        repo.mark_incomplete(999)