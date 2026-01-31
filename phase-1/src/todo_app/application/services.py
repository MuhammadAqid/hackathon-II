"""Todo management services for the application layer."""

from typing import List
from ..domain.models import Todo
from ..domain.repository import TodoRepository, InMemoryTodoRepository
from .exceptions import TodoNotFoundError, InvalidTodoError


class TodoService:
    """Service class for managing todo operations."""

    def __init__(self, repository: TodoRepository = None):
        """Initialize the service with a repository."""
        self._repository = repository or InMemoryTodoRepository()

    def add_todo(self, title: str) -> Todo:
        """Add a new todo with the given title."""
        # Validate input
        if not title or not title.strip():
            raise InvalidTodoError("Todo title cannot be empty or whitespace-only")

        # Create a new todo and add it to the repository
        todo = Todo(id=None, title=title, completed=False)
        return self._repository.add(todo)

    def list_todos(self) -> List[Todo]:
        """List all todos."""
        return self._repository.get_all()

    def update_todo(self, todo_id: int, title: str = None, completed: bool = None) -> Todo:
        """Update an existing todo."""
        # Check if title is valid if provided
        if title is not None and (not title or not title.strip()):
            raise InvalidTodoError("Todo title cannot be empty or whitespace-only")

        return self._repository.update(todo_id, title, completed)

    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by its ID."""
        return self._repository.delete(todo_id)

    def mark_complete(self, todo_id: int) -> Todo:
        """Mark a todo as complete."""
        return self._repository.mark_complete(todo_id)

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Mark a todo as incomplete."""
        return self._repository.mark_incomplete(todo_id)

    def get_todo(self, todo_id: int) -> Todo:
        """Get a todo by its ID."""
        return self._repository.get_by_id(todo_id)