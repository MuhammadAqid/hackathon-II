---
description: "Task list for Phase I In-Memory Python Console Todo App"
---

# Tasks: Phase I – In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks included as specified in feature requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure in src/todo_app/
- [x] T002 [P] Create domain package with __init__.py in src/todo_app/domain/__init__.py
- [x] T003 [P] Create application package with __init__.py in src/todo_app/application/__init__.py
- [x] T004 [P] Create cli package with __init__.py in src/todo_app/cli/__init__.py
- [x] T005 Create tests directory structure with unit and integration subdirectories
- [x] T006 Create pyproject.toml with basic project configuration
- [x] T007 Create __main__.py entry point in src/__main__.py

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T008 Create Todo model class in src/todo_app/domain/models.py
- [x] T009 Create TodoRepository abstract interface in src/todo_app/domain/repository.py
- [x] T0010 Create InMemoryTodoRepository implementation in src/todo_app/domain/repository.py
- [x] T0011 Create custom exception classes in src/todo_app/application/exceptions.py
- [x] T0012 Create TodoService class in src/todo_app/application/services.py
- [x] T0013 Set up argparse in src/todo_app/cli/parsers.py
- [x] T0014 Create command handler functions in src/todo_app/cli/commands.py
- [x] T0015 Create main application entry point in src/todo_app/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to the list and view all existing todos in the console application, providing the core functionality for basic task management without persistence.

**Independent Test**: The user can run the application, add a new todo item, and then list all todos to verify it was added successfully. This delivers the core value of being able to track tasks.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T016 [P] [US1] Unit test for Todo model in tests/unit/test_domain/test_models.py
- [x] T017 [P] [US1] Unit test for InMemoryTodoRepository add method in tests/unit/test_domain/test_repository.py
- [x] T018 [P] [US1] Unit test for InMemoryTodoRepository get_all method in tests/unit/test_domain/test_repository.py
- [x] T019 [P] [US1] Unit test for TodoService add_todo method in tests/unit/test_application/test_services.py
- [x] T020 [P] [US1] Integration test for add and list CLI commands in tests/integration/test_cli/test_commands.py

### Implementation for User Story 1

- [x] T021 [P] [US1] Implement Todo model with id, title, completed properties in src/todo_app/domain/models.py
- [x] T022 [P] [US1] Implement TodoRepository abstract interface in src/todo_app/domain/repository.py
- [x] T023 [US1] Implement InMemoryTodoRepository with add() and get_all() methods in src/todo_app/domain/repository.py
- [x] T024 [US1] Implement TodoService with add_todo() and list_todos() methods in src/todo_app/application/services.py
- [x] T025 [US1] Implement add_command() handler in src/todo_app/cli/commands.py
- [x] T026 [US1] Implement list_command() handler in src/todo_app/cli/commands.py
- [x] T027 [US1] Connect add and list commands to main CLI in src/todo_app/cli/main.py
- [x] T028 [US1] Add validation for non-empty todo titles in src/todo_app/domain/models.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Todos (Priority: P2)

**Goal**: Enable users to modify the text of existing todo items or remove them from the list entirely, allowing for maintaining an accurate task list.

**Independent Test**: User can select a todo by ID/index, update its text, and verify the change persists in the list. Similarly, user can delete a todo and confirm it's removed from the list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T029 [P] [US2] Unit test for TodoService update_todo method in tests/unit/test_application/test_services.py
- [x] T030 [P] [US2] Unit test for TodoService delete_todo method in tests/unit/test_application/test_services.py
- [x] T031 [P] [US2] Integration test for update and delete CLI commands in tests/integration/test_cli/test_commands.py

### Implementation for User Story 2

- [x] T032 [P] [US2] Extend InMemoryTodoRepository with update() and delete() methods in src/todo_app/domain/repository.py
- [x] T033 [US2] Implement TodoService update_todo() and delete_todo() methods in src/todo_app/application/services.py
- [x] T034 [US2] Implement update_command() handler in src/todo_app/cli/commands.py
- [x] T035 [US2] Implement delete_command() handler in src/todo_app/cli/commands.py
- [x] T036 [US2] Connect update and delete commands to main CLI in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todos Complete/Incomplete (Priority: P3)

**Goal**: Enable users to mark todos as complete or incomplete to track progress on their tasks, providing status management for task tracking.

**Independent Test**: User can mark a todo as complete/incomplete and see the status reflected in the list view, enabling effective progress tracking.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T037 [P] [US3] Unit test for TodoService mark_complete method in tests/unit/test_application/test_services.py
- [x] T038 [P] [US3] Unit test for TodoService mark_incomplete method in tests/unit/test_application/test_services.py
- [x] T039 [P] [US3] Integration test for complete and incomplete CLI commands in tests/integration/test_cli/test_commands.py

### Implementation for User Story 3

- [x] T040 [P] [US3] Extend InMemoryTodoRepository with mark_complete() and mark_incomplete() methods in src/todo_app/domain/repository.py
- [x] T041 [US3] Implement TodoService mark_complete() and mark_incomplete() methods in src/todo_app/application/services.py
- [x] T042 [US3] Implement complete_command() handler in src/todo_app/cli/commands.py
- [x] T043 [US3] Implement incomplete_command() handler in src/todo_app/cli/commands.py
- [x] T044 [US3] Connect complete and incomplete commands to main CLI in src/todo_app/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Error Handling and Edge Cases (Priority: P4)

**Goal**: Handle invalid user input gracefully with clear error messages, addressing edge cases like invalid IDs, empty text, or malformed commands.

**Independent Test**: The system provides meaningful error messages for invalid operations 100% of the time and handles edge cases without crashing.

### Tests for Error Handling (OPTIONAL - only if tests requested) ⚠️

- [x] T045 [P] [US4] Unit test for exception handling in TodoService in tests/unit/test_application/test_services.py
- [x] T046 [P] [US4] Integration test for error scenarios in tests/integration/test_cli/test_commands.py

### Implementation for Error Handling

- [x] T047 [P] [US4] Implement custom exception classes in src/todo_app/application/exceptions.py
- [x] T048 [US4] Add error handling for invalid todo IDs in repository methods
- [x] T049 [US4] Add error handling for empty todo titles in service methods
- [x] T050 [US4] Add error handling to CLI command handlers with appropriate exit codes
- [x] T051 [US4] Improve error messaging for better user experience

**Checkpoint**: The application now handles all error scenarios gracefully

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T052 [P] Documentation updates in README.md
- [x] T053 Code cleanup and refactoring
- [x] T054 [P] Additional unit tests (if requested) in tests/unit/
- [x] T055 Security hardening
- [x] T056 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Error Handling (Phase 6)**: Depends on core functionality being implemented
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after core functionality is implemented

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Todo model in tests/unit/test_domain/test_models.py"
Task: "Unit test for InMemoryTodoRepository add method in tests/unit/test_domain/test_repository.py"
Task: "Unit test for InMemoryTodoRepository get_all method in tests/unit/test_domain/test_repository.py"
Task: "Unit test for TodoService add_todo method in tests/unit/test_application/test_services.py"
Task: "Integration test for add and list CLI commands in tests/integration/test_cli/test_commands.py"

# Launch all models for User Story 1 together:
Task: "Implement Todo model with id, title, completed properties in src/todo_app/domain/models.py"
Task: "Implement TodoRepository abstract interface in src/todo_app/domain/repository.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence