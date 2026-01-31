"""Todo entity representing a single task."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """Represents a single task with properties for identification, content, and status."""

    id: int
    title: str
    completed: bool = False

    def __post_init__(self):
        """Validate the todo after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Todo title cannot be empty or whitespace-only")
        self.title = self.title.strip()


class TodoList:
    """Container for multiple Todo items that provides convenience methods for bulk operations."""

    def __init__(self):
        """Initialize an empty todo list."""
        self._todos = {}

    def add_todo(self, title: str) -> 'Todo':
        """Creates and adds a new todo."""
        # Find next available ID
        next_id = 1
        while next_id in self._todos:
            next_id += 1

        todo = Todo(id=next_id, title=title)
        self._todos[todo.id] = todo
        return todo

    def get_pending_todos(self) -> list['Todo']:
        """Returns only incomplete todos."""
        return [todo for todo in self._todos.values() if not todo.completed]

    def get_completed_todos(self) -> list['Todo']:
        """Returns only completed todos."""
        return [todo for todo in self._todos.values() if todo.completed]

    def get_all_todos(self) -> list['Todo']:
        """Returns all todos regardless of completion status."""
        return list(self._todos.values())

    def count_pending(self) -> int:
        """Returns number of pending todos."""
        return len(self.get_pending_todos())

    def count_completed(self) -> int:
        """Returns number of completed todos."""
        return len(self.get_completed_todos())

    def clear_completed(self) -> int:
        """Removes all completed todos, returns count of deleted items."""
        completed_ids = [todo.id for todo in self.get_completed_todos()]
        for todo_id in completed_ids:
            del self._todos[todo_id]
        return len(completed_ids)