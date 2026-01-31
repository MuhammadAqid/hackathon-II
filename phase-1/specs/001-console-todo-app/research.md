# Research: Phase I – In-Memory Python Console Todo App

## Decision: CLI Framework Choice
**Rationale**: For a simple console application with no external dependencies, Python's built-in `argparse` module is the most appropriate choice. It's part of the standard library, lightweight, and provides all necessary functionality for parsing command-line arguments without adding external dependencies.
**Alternatives considered**:
- Click: More feature-rich but introduces external dependency
- Typer: Modern alternative but introduces external dependency
- Plain sys.argv: Too low-level and error-prone

## Decision: In-Memory Storage Implementation
**Rationale**: Since the requirement is for in-memory storage only, a simple Python list/dict combination will suffice. This keeps the implementation simple while meeting the constraint of no external storage dependencies. The TodoRepository will maintain a dictionary mapping unique IDs to Todo objects.
**Alternatives considered**:
- Third-party in-memory databases: Unnecessary complexity
- Custom data structures: Over-engineering for simple requirements

## Decision: Unique ID Generation
**Rationale**: For a simple in-memory application, using a simple counter that increments with each new todo is sufficient. This approach is straightforward and meets the requirement for unique identifiers without external dependencies.
**Alternatives considered**:
- UUID: More complex than needed for in-memory application
- Timestamp-based: Potential collisions and complexity

## Decision: Error Handling Strategy
**Rationale**: Following Python best practices, custom exception classes will be created for domain-specific errors (e.g., TodoNotFound, InvalidTodoOperation). This provides clear error signaling while maintaining clean separation of concerns.
**Alternatives considered**:
- Generic exceptions: Less informative and harder to handle appropriately
- Return codes: Unpythonic and harder to manage

## Decision: Testing Approach
**Rationale**: Using pytest for testing as it's the de facto standard in Python testing. Unit tests will focus on individual components in isolation, while integration tests will verify the CLI interface works correctly with the underlying services.
**Alternatives considered**:
- unittest: Built-in but less convenient than pytest
- nose: Deprecated framework

## Decision: Project Structure
**Rationale**: Following clean architecture principles with clear separation between domain (business logic), application (use cases), and presentation (CLI) layers. This makes the code more maintainable and testable while supporting future extensibility.
**Alternatives considered**:
- Monolithic structure: Harder to test and maintain
- MVC pattern: Not ideal for CLI applications