# CLI Command Contracts: Phase I – In-Memory Python Console Todo App

## Command Structure

The application follows a consistent command pattern:
```
todo-app <command> [arguments] [options]
```

## Available Commands

### Add Todo
**Command**: `add <title>`
**Arguments**:
- `title` (required): The text content of the new todo
**Options**: None
**Success Response**: Prints confirmation with the new todo's ID
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app add "Buy groceries"
todo-app add "Finish project documentation"
```

### List Todos
**Command**: `list`
**Arguments**: None
**Options**: None
**Success Response**: Prints all todos in a formatted table with ID, status, and title
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app list
```

### Update Todo
**Command**: `update <id> <new_title>`
**Arguments**:
- `id` (required): The numeric ID of the todo to update
- `new_title` (required): The new text content for the todo
**Options**: None
**Success Response**: Prints confirmation of the update
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app update 1 "Buy groceries and cook dinner"
```

### Delete Todo
**Command**: `delete <id>`
**Arguments**:
- `id` (required): The numeric ID of the todo to delete
**Options**: None
**Success Response**: Prints confirmation of deletion
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app delete 1
```

### Mark Complete
**Command**: `complete <id>`
**Arguments**:
- `id` (required): The numeric ID of the todo to mark as complete
**Options**: None
**Success Response**: Prints confirmation of completion status change
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app complete 1
```

### Mark Incomplete
**Command**: `incomplete <id>`
**Arguments**:
- `id` (required): The numeric ID of the todo to mark as incomplete
**Options**: None
**Success Response**: Prints confirmation of completion status change
**Error Response**: Prints error message and exits with non-zero status

**Examples**:
```
todo-app incomplete 1
```

## Error Handling Contract

All commands follow consistent error handling:
- Invalid command: Print help text and exit with status 1
- Invalid arguments: Print specific error and exit with status 1
- Missing todo ID: Print "Todo not found" and exit with status 1
- Empty todo title: Print validation error and exit with status 1
- Other errors: Print generic error message and exit with status 1

## Exit Codes
- 0: Success
- 1: General error
- 2: Invalid usage