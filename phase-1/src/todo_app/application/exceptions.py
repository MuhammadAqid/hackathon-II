"""Custom exception classes for the todo application."""


class TodoNotFoundError(Exception):
    """Raised when attempting to access a non-existent todo."""
    pass


class InvalidTodoError(Exception):
    """Raised when attempting to create or update a todo with invalid data."""
    pass