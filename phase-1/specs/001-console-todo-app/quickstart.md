# Quickstart Guide: Phase I – In-Memory Python Console Todo App

## Prerequisites

- Python 3.13 or higher
- UV package manager installed

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

### Running the Application

The todo application can be run in several ways:

1. Using Python module execution:
   ```bash
   python -m src.todo_app.cli.main
   ```

2. If configured as a script in pyproject.toml:
   ```bash
   todo-app
   ```

### Available Commands

#### Add a new todo
```bash
python -m src.todo_app.cli.main add "Buy groceries"
```

#### List all todos
```bash
python -m src.todo_app.cli.main list
```

#### Update a todo
```bash
python -m src.todo_app.cli.main update 1 "Buy groceries and cook dinner"
```

#### Delete a todo
```bash
python -m src.todo_app.cli.main delete 1
```

#### Mark a todo as complete
```bash
python -m src.todo_app.cli.main complete 1
```

#### Mark a todo as incomplete
```bash
python -m src.todo_app.cli.main incomplete 1
```

### Expected Output Formats

- **List command**: Shows all todos with ID, status (✓ for complete, ○ for incomplete), and title
- **Add command**: Confirms addition with the new todo's ID
- **Update/Delete/Complete/Incomplete commands**: Confirm the action taken

## Development

### Running Tests

Execute all tests using pytest:
```bash
pytest
```

To run specific test categories:
```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/
```

### Project Structure

The project follows a layered architecture:
- `src/todo_app/domain/` - Business logic and entities
- `src/todo_app/application/` - Use case implementations
- `src/todo_app/cli/` - Command-line interface
- `tests/` - Unit and integration tests

## Troubleshooting

- If you get import errors, ensure you're running from the project root
- If commands don't work, verify that the application entry point is properly configured
- For issues with specific commands, check that the todo ID exists before attempting operations