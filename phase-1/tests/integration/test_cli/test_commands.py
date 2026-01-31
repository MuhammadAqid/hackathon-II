"""Integration tests for CLI commands."""

import subprocess
import sys
import os
from unittest.mock import patch
import pytest


def test_add_and_list_command_integration():
    """Test adding and listing todos via CLI commands."""
    # Test adding a todo
    result_add = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'add', 'Test integration todo'
    ], capture_output=True, text=True)

    assert result_add.returncode == 0
    assert "Added todo with ID:" in result_add.stdout

    # Test listing todos
    result_list = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'list'
    ], capture_output=True, text=True)

    assert result_list.returncode == 0
    assert "Test integration todo" in result_list.stdout
    assert "○" in result_list.stdout  # Indicates pending status


def test_update_command_integration():
    """Test updating a todo via CLI command."""
    # First add a todo
    result_add = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'add', 'Original title'
    ], capture_output=True, text=True)

    assert result_add.returncode == 0
    # Extract the ID from the output
    output_lines = result_add.stdout.split('\n')
    id_line = [line for line in output_lines if "Added todo with ID:" in line][0]
    todo_id = int(id_line.split(': ')[1])

    # Update the todo
    result_update = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'update', str(todo_id), 'Updated title'
    ], capture_output=True, text=True)

    assert result_update.returncode == 0
    assert f"Updated todo with ID: {todo_id}" in result_update.stdout

    # Verify the update by listing
    result_list = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'list'
    ], capture_output=True, text=True)

    assert result_list.returncode == 0
    assert "Updated title" in result_list.stdout


def test_delete_command_integration():
    """Test deleting a todo via CLI command."""
    # First add a todo
    result_add = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'add', 'Todo to delete'
    ], capture_output=True, text=True)

    assert result_add.returncode == 0
    # Extract the ID from the output
    output_lines = result_add.stdout.split('\n')
    id_line = [line for line in output_lines if "Added todo with ID:" in line][0]
    todo_id = int(id_line.split(': ')[1])

    # Delete the todo
    result_delete = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'delete', str(todo_id)
    ], capture_output=True, text=True)

    assert result_delete.returncode == 0
    assert f"Deleted todo with ID: {todo_id}" in result_delete.stdout

    # Verify the deletion by listing (should not contain the deleted todo)
    result_list = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'list'
    ], capture_output=True, text=True)

    assert result_list.returncode == 0
    assert "Todo to delete" not in result_list.stdout


def test_complete_command_integration():
    """Test marking a todo as complete via CLI command."""
    # First add a todo
    result_add = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'add', 'Todo to complete'
    ], capture_output=True, text=True)

    assert result_add.returncode == 0
    # Extract the ID from the output
    output_lines = result_add.stdout.split('\n')
    id_line = [line for line in output_lines if "Added todo with ID:" in line][0]
    todo_id = int(id_line.split(': ')[1])

    # Mark as complete
    result_complete = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'complete', str(todo_id)
    ], capture_output=True, text=True)

    assert result_complete.returncode == 0
    assert f"Marked todo with ID {todo_id} as complete" in result_complete.stdout

    # Verify the completion by listing (should show as complete)
    result_list = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'list'
    ], capture_output=True, text=True)

    assert result_list.returncode == 0
    assert "Todo to complete" in result_list.stdout
    assert "✓" in result_list.stdout  # Indicates completed status


def test_incomplete_command_integration():
    """Test marking a todo as incomplete via CLI command."""
    # First add a todo
    result_add = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'add', 'Todo to mark incomplete'
    ], capture_output=True, text=True)

    assert result_add.returncode == 0
    # Extract the ID from the output
    output_lines = result_add.stdout.split('\n')
    id_line = [line for line in output_lines if "Added todo with ID:" in line][0]
    todo_id = int(id_line.split(': ')[1])

    # Mark as complete first
    result_complete = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'complete', str(todo_id)
    ], capture_output=True, text=True)

    assert result_complete.returncode == 0

    # Now mark as incomplete
    result_incomplete = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'incomplete', str(todo_id)
    ], capture_output=True, text=True)

    assert result_incomplete.returncode == 0
    assert f"Marked todo with ID {todo_id} as incomplete" in result_incomplete.stdout

    # Verify the incompleteness by listing (should show as incomplete)
    result_list = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'list'
    ], capture_output=True, text=True)

    assert result_list.returncode == 0
    assert "Todo to mark incomplete" in result_list.stdout
    assert "○" in result_list.stdout  # Indicates pending status


def test_invalid_command_shows_help():
    """Test that invalid command shows help."""
    result = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'invalidcommand'
    ], capture_output=True, text=True)

    assert result.returncode != 0


def test_missing_todo_id_error():
    """Test that operations on non-existent todo IDs produce appropriate errors."""
    result = subprocess.run([
        sys.executable, '-m', 'src.todo_app.cli.main', 'update', '999', 'New title'
    ], capture_output=True, text=True)

    # Should return error code
    assert result.returncode != 0
    assert "not found" in result.stderr.lower() or "not found" in result.stdout.lower()