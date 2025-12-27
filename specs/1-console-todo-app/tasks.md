---
description: "Task list for Console Todo Application implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan: src/, src/models/, src/services/, src/cli/, tests/, tests/unit/, tests/integration/
- [X] T002 Initialize Python project with pyproject.toml for Python 3.13+ using standard library only
- [X] T003 [P] Configure pytest for unit and integration testing in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create TodoItem data model in src/models/todo_item.py
- [X] T005 [P] Create TodoList data model in src/models/todo_item.py (in same file)
- [X] T006 Create todo service interface in src/services/todo_service.py
- [X] T007 Setup in-memory storage mechanism for todos in src/services/todo_service.py
- [X] T008 Create main CLI application structure in src/cli/main.py
- [X] T009 Setup basic menu loop in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list through the console interface with unique IDs

**Independent Test**: User can run the application, enter the add command, provide a title, and see the item appear in their todo list with a unique ID.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US1] Unit test for TodoItem creation in tests/unit/test_todo_item.py
- [X] T011 [P] [US1] Unit test for add_todo functionality in tests/unit/test_todo_service.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Implement TodoItem class with id, title, description, completed fields in src/models/todo_item.py
- [X] T013 [P] [US1] Implement TodoList class with items storage and next_id counter in src/models/todo_item.py
- [X] T014 [US1] Implement add_todo method in src/services/todo_service.py (depends on T012, T013)
- [X] T015 [US1] Implement input validation for title in src/services/todo_service.py
- [X] T016 [US1] Add add todo menu option to main.py in src/cli/main.py
- [X] T017 [US1] Implement add todo user input handling in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo Items (Priority: P1)

**Goal**: Enable users to view all their todo items in a formatted list showing ID, title, description, and completion status

**Independent Test**: User can run the application and view all their todo items in a clear, readable format with all relevant information.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T018 [P] [US2] Unit test for get_all_todos functionality in tests/unit/test_todo_service.py
- [X] T019 [P] [US2] Test for formatted display of todos in tests/unit/test_view_todos.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Implement get_all_todos method in src/services/todo_service.py
- [X] T021 [US2] Implement formatted display of todos in src/cli/main.py
- [X] T022 [US2] Add view todos menu option to main.py in src/cli/main.py
- [X] T023 [US2] Implement view todos user input handling in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Complete Todo Items (Priority: P2)

**Goal**: Enable users to mark todo items as complete by specifying the item ID

**Independent Test**: User can mark an item as complete and see the change reflected when viewing the list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US3] Unit test for complete_todo functionality in tests/unit/test_complete_todos.py
- [X] T025 [P] [US3] Test for error handling with invalid IDs in tests/unit/test_complete_todos.py

### Implementation for User Story 3

- [X] T026 [P] [US3] Implement complete_todo method in src/services/todo_service.py
- [X] T027 [US3] Add complete todo menu option to main.py in src/cli/main.py
- [X] T028 [US3] Implement complete todo user input handling in src/cli/main.py
- [X] T029 [US3] Add validation for ID existence in src/services/todo_service.py

**Checkpoint**: User Stories 1, 2, and 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todo Items (Priority: P3)

**Goal**: Enable users to remove todo items from their list by specifying the item ID

**Independent Test**: User can delete an item and confirm it no longer appears in the list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T030 [P] [US4] Unit test for delete_todo functionality in tests/unit/test_delete_todos.py
- [X] T031 [P] [US4] Test for error handling with invalid IDs in tests/unit/test_delete_todos.py

### Implementation for User Story 4

- [X] T032 [P] [US4] Implement delete_todo method in src/services/todo_service.py
- [X] T033 [US4] Add delete todo menu option to main.py in src/cli/main.py
- [X] T034 [US4] Implement delete todo user input handling in src/cli/main.py
- [X] T035 [US4] Add validation for ID existence in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Add error handling for all user inputs in src/cli/main.py
- [X] T037 [P] Add comprehensive error messages as per contract in src/cli/main.py
- [X] T038 [P] Add input validation across all operations in src/services/todo_service.py
- [X] T039 [P] Add edge case handling for special characters, long inputs, etc. in src/services/todo_service.py
- [X] T040 [P] Documentation updates in README.md
- [X] T041 Code cleanup and refactoring
- [X] T042 [P] Integration tests in tests/integration/test_cli_flow.py
- [X] T043 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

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
Task: "Unit test for TodoItem creation in tests/unit/test_todo_item.py"
Task: "Unit test for add_todo functionality in tests/unit/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoItem class with id, title, description, completed fields in src/models/todo_item.py"
Task: "Implement TodoList class with items storage and next_id counter in src/models/todo_item.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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