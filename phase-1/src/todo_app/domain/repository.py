"""Repository interface for managing Todo entities in memory."""

from abc import ABC, abstractmethod
from typing import List
from .models import Todo


class TodoRepository(ABC):
    """Abstract interface for managing Todo entities in memory."""

    @abstractmethod
    def add(self, todo: Todo) -> Todo:
        """Adds a new todo and returns it with assigned ID."""
        pass

    @abstractmethod
    def get_by_id(self, todo_id: int) -> Todo:
        """Retrieves a todo by its ID or raises exception if not found."""
        pass

    @abstractmethod
    def get_all(self) -> List[Todo]:
        """Returns all todos in the repository."""
        pass

    @abstractmethod
    def update(self, todo_id: int, title: str = None, completed: bool = None) -> Todo:
        """Updates todo properties."""
        pass

    @abstractmethod
    def delete(self, todo_id: int) -> bool:
        """Removes a todo by ID, returns True if successful."""
        pass

    @abstractmethod
    def mark_complete(self, todo_id: int) -> Todo:
        """Marks a todo as completed."""
        pass

    @abstractmethod
    def mark_incomplete(self, todo_id: int) -> Todo:
        """Marks a todo as incomplete."""
        pass


class InMemoryTodoRepository(TodoRepository):
    """In-memory implementation of TodoRepository."""

    def __init__(self):
        """Initialize an empty repository."""
        self._todos = {}
        self._next_id = 1

    def add(self, todo: Todo) -> Todo:
        """Adds a new todo and returns it with assigned ID."""
        # If the todo doesn't have an ID (meaning it's a new one), assign next available ID
        if todo.id is None or todo.id <= 0:
            new_id = self._next_id
            while new_id in self._todos:
                new_id += 1
            todo.id = new_id
            self._next_id = new_id + 1
        else:
            # If ID is provided, ensure it's unique
            new_id = todo.id
            while new_id in self._todos:
                new_id += 1
            todo.id = new_id
            if new_id >= self._next_id:
                self._next_id = new_id + 1

        self._todos[todo.id] = todo
        return todo

    def get_by_id(self, todo_id: int) -> Todo:
        """Retrieves a todo by its ID or raises exception if not found."""
        if todo_id not in self._todos:
            from ..application.exceptions import TodoNotFoundError
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        return self._todos[todo_id]

    def get_all(self) -> List[Todo]:
        """Returns all todos in the repository."""
        return list(self._todos.values())

    def update(self, todo_id: int, title: str = None, completed: bool = None) -> Todo:
        """Updates todo properties."""
        todo = self.get_by_id(todo_id)

        # Prepare updated values
        new_title = title if title is not None else todo.title
        new_completed = completed if completed is not None else todo.completed

        # Create a new todo with updated values to trigger validation
        updated_todo = Todo(id=todo.id, title=new_title, completed=new_completed)
        self._todos[todo.id] = updated_todo
        return updated_todo

    def delete(self, todo_id: int) -> bool:
        """Removes a todo by ID, returns True if successful."""
        if todo_id not in self._todos:
            return False
        del self._todos[todo_id]
        return True

    def mark_complete(self, todo_id: int) -> Todo:
        """Marks a todo as completed."""
        todo = self.get_by_id(todo_id)
        todo.completed = True
        return todo

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Marks a todo as incomplete."""
        todo = self.get_by_id(todo_id)
        todo.completed = False
        return todo