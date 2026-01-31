"""Unit tests for Todo model in the domain layer."""

import pytest
from src.todo_app.domain.models import Todo


def test_todo_creation_with_valid_data():
    """Test creating a todo with valid data."""
    todo = Todo(id=1, title="Test todo", completed=False)

    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed is False


def test_todo_creation_with_completed_true():
    """Test creating a todo with completed status as True."""
    todo = Todo(id=1, title="Test todo", completed=True)

    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed is True


def test_todo_default_completion_status():
    """Test that todo is not completed by default."""
    todo = Todo(id=1, title="Test todo")

    assert todo.id == 1
    assert todo.title == "Test todo"
    assert todo.completed is False


def test_todo_title_validation_empty():
    """Test that creating a todo with empty title raises ValueError."""
    with pytest.raises(ValueError, match="Todo title cannot be empty or whitespace-only"):
        Todo(id=1, title="")


def test_todo_title_validation_whitespace_only():
    """Test that creating a todo with whitespace-only title raises ValueError."""
    with pytest.raises(ValueError, match="Todo title cannot be empty or whitespace-only"):
        Todo(id=1, title="   ")


def test_todo_title_stripped():
    """Test that todo title is stripped of leading/trailing whitespace."""
    todo = Todo(id=1, title="  Test todo  ")

    assert todo.title == "Test todo"


def test_todo_list_initialization():
    """Test initializing an empty TodoList."""
    from src.todo_app.domain.models import TodoList

    todo_list = TodoList()

    assert len(todo_list.get_all_todos()) == 0
    assert todo_list.count_pending() == 0
    assert todo_list.count_completed() == 0


def test_todo_list_add_todo():
    """Test adding a todo to the TodoList."""
    from src.todo_app.domain.models import TodoList

    todo_list = TodoList()
    todo = todo_list.add_todo("Test todo")

    assert todo.id == 1
    assert todo.title == "Test todo"
    assert len(todo_list.get_all_todos()) == 1
    assert todo_list.get_all_todos()[0] == todo


def test_todo_list_get_pending_and_completed():
    """Test getting pending and completed todos."""
    from src.todo_app.domain.models import TodoList

    todo_list = TodoList()
    pending_todo = todo_list.add_todo("Pending todo")
    completed_todo = todo_list.add_todo("Completed todo")

    # Manually set one as completed
    completed_todo.completed = True

    pending_todos = todo_list.get_pending_todos()
    completed_todos = todo_list.get_completed_todos()

    assert len(pending_todos) == 1
    assert len(completed_todos) == 1
    assert pending_todos[0].title == "Pending todo"
    assert completed_todos[0].title == "Completed todo"


def test_todo_list_counts():
    """Test counting pending and completed todos."""
    from src.todo_app.domain.models import TodoList

    todo_list = TodoList()
    todo_list.add_todo("Pending todo 1")
    todo_list.add_todo("Pending todo 2")
    completed_todo = todo_list.add_todo("Completed todo")
    completed_todo.completed = True

    assert todo_list.count_pending() == 2
    assert todo_list.count_completed() == 1


def test_todo_list_clear_completed():
    """Test clearing completed todos."""
    from src.todo_app.domain.models import TodoList

    todo_list = TodoList()
    todo_list.add_todo("Pending todo")
    completed_todo1 = todo_list.add_todo("Completed todo 1")
    completed_todo2 = todo_list.add_todo("Completed todo 2")
    completed_todo1.completed = True
    completed_todo2.completed = True

    cleared_count = todo_list.clear_completed()

    assert cleared_count == 2
    assert len(todo_list.get_all_todos()) == 1
    assert len(todo_list.get_completed_todos()) == 0
    assert len(todo_list.get_pending_todos()) == 1