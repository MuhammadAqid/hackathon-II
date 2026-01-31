# Data Model: Phase I – In-Memory Python Console Todo App

## Todo Entity

**Definition**: Represents a single task with properties for identification, content, and status.

**Attributes**:
- `id`: Unique identifier for the todo (integer, auto-generated)
- `title`: Text content of the todo (string, required, non-empty)
- `completed`: Status indicating completion (boolean, default: False)

**Validation Rules**:
- Title must not be empty or whitespace-only (from edge case requirements)
- ID must be unique within the system
- ID must be assigned when todo is created

**State Transitions**:
- Pending (completed=False) → Completed (completed=True) when marked complete
- Completed (completed=True) → Pending (completed=False) when marked incomplete

## TodoRepository Interface

**Definition**: Abstract interface for managing Todo entities in memory.

**Methods**:
- `add(todo: Todo) -> Todo`: Adds a new todo and returns it with assigned ID
- `get_by_id(todo_id: int) -> Todo`: Retrieves a todo by its ID or raises exception if not found
- `get_all() -> List[Todo]`: Returns all todos in the repository
- `update(todo_id: int, title: str = None, completed: bool = None) -> Todo`: Updates todo properties
- `delete(todo_id: int) -> bool`: Removes a todo by ID, returns True if successful
- `mark_complete(todo_id: int) -> Todo`: Marks a todo as completed
- `mark_incomplete(todo_id: int) -> Todo`: Marks a todo as incomplete

**Error Conditions**:
- `TodoNotFoundError`: Raised when attempting to access a non-existent todo
- `InvalidTodoError`: Raised when attempting to create or update a todo with invalid data

## TodoList Container

**Definition**: A container for multiple Todo items that provides convenience methods for bulk operations.

**Methods**:
- `add_todo(title: str) -> Todo`: Creates and adds a new todo
- `get_pending_todos() -> List[Todo]`: Returns only incomplete todos
- `get_completed_todos() -> List[Todo]`: Returns only completed todos
- `get_all_todos() -> List[Todo]`: Returns all todos regardless of completion status
- `count_pending() -> int`: Returns number of pending todos
- `count_completed() -> int`: Returns number of completed todos
- `clear_completed() -> int`: Removes all completed todos, returns count of deleted items

**Relationships**:
- Contains zero or more Todo entities
- Provides aggregate operations on the collection of todos