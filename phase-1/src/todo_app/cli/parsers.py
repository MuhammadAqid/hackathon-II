"""Command line argument parsers for the todo application."""

import argparse


def create_parser():
    """Create and configure the argument parser for the todo application."""
    parser = argparse.ArgumentParser(
        prog='todo-app',
        description='Manage your todos from the command line'
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new todo')
    add_parser.add_argument('title', nargs='+', help='The title of the todo')

    # List command
    list_parser = subparsers.add_parser('list', help='List all todos')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a todo')
    update_parser.add_argument('id', type=int, help='The ID of the todo to update')
    update_parser.add_argument('title', nargs='+', help='The new title for the todo')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a todo')
    delete_parser.add_argument('id', type=int, help='The ID of the todo to delete')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a todo as complete')
    complete_parser.add_argument('id', type=int, help='The ID of the todo to mark complete')

    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a todo as incomplete')
    incomplete_parser.add_argument('id', type=int, help='The ID of the todo to mark incomplete')

    return parser