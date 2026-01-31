"""Command handlers for the todo application."""

from typing import List
from ..application.services import TodoService


def add_command(service: TodoService, args) -> int:
    """Handle the add command."""
    title = ' '.join(args.title)
    try:
        todo = service.add_todo(title)
        print(f"Added todo with ID: {todo.id}")
        return 0
    except Exception as e:
        print(f"Error adding todo: {e}")
        return 1


def list_command(service: TodoService, args) -> int:
    """Handle the list command."""
    try:
        todos = service.list_todos()
        if not todos:
            print("No todos found.")
        else:
            print("ID\tStatus\tTitle")
            print("--\t------\t-----")
            for todo in sorted(todos, key=lambda t: t.id):
                status = "✓" if todo.completed else "○"
                print(f"{todo.id}\t{status}\t{todo.title}")
        return 0
    except Exception as e:
        print(f"Error listing todos: {e}")
        return 1


def update_command(service: TodoService, args) -> int:
    """Handle the update command."""
    title = ' '.join(args.title)
    try:
        todo = service.update_todo(args.id, title=title)
        print(f"Updated todo with ID: {todo.id}")
        return 0
    except Exception as e:
        print(f"Error updating todo: {e}")
        return 1


def delete_command(service: TodoService, args) -> int:
    """Handle the delete command."""
    try:
        success = service.delete_todo(args.id)
        if success:
            print(f"Deleted todo with ID: {args.id}")
            return 0
        else:
            print(f"Todo with ID {args.id} not found")
            return 1
    except Exception as e:
        print(f"Error deleting todo: {e}")
        return 1


def complete_command(service: TodoService, args) -> int:
    """Handle the complete command."""
    try:
        todo = service.mark_complete(args.id)
        print(f"Marked todo with ID {todo.id} as complete")
        return 0
    except Exception as e:
        print(f"Error marking todo as complete: {e}")
        return 1


def incomplete_command(service: TodoService, args) -> int:
    """Handle the incomplete command."""
    try:
        todo = service.mark_incomplete(args.id)
        print(f"Marked todo with ID {todo.id} as incomplete")
        return 0
    except Exception as e:
        print(f"Error marking todo as incomplete: {e}")
        return 1