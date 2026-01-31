# In-Memory Python Console Todo App

A command-line Todo application that manages tasks entirely in memory using a clean, modular Python project structure.

## Features

- Add, list, update, delete, and mark todos as complete/incomplete
- In-memory storage (no files, no database)
- Clean CLI interface
- Deterministic behavior with clear error messages

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -e .
   ```

## Usage

```bash
# Add a new todo
python -m src.todo_app.cli.main add "Buy groceries"

# List all todos
python -m src.todo_app.cli.main list

# Update a todo
python -m src.todo_app.cli.main update 1 "Buy groceries and cook dinner"

# Delete a todo
python -m src.todo_app.cli.main delete 1

# Mark a todo as complete
python -m src.todo_app.cli.main complete 1

# Mark a todo as incomplete
python -m src.todo_app.cli.main incomplete 1
```

## Architecture

The application follows clean architecture principles with separation of concerns:

- **Domain Layer**: Business logic and entities (Todo, TodoList)
- **Application Layer**: Use cases and services (TodoService)
- **Presentation Layer**: CLI interface and command handlers

## Testing

Run the tests using pytest:

```bash
pytest
```

## Limitations

- Data is stored only in memory and does not persist between application runs
- Designed as a console application with no GUI