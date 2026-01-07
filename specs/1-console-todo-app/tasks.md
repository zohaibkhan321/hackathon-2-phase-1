---
description: "Task list template for feature implementation"
---

# Tasks: Console Todo App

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

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure following constitution principles

- [x] T001 Create project structure per implementation plan ensuring separation of concerns
- [x] T002 Initialize Python project with basic directory structure in src/todo_app/
- [x] T003 [P] Create __init__.py files in all directories: src/todo_app/__init__.py, src/todo_app/models/__init__.py, src/todo_app/services/__init__.py, src/todo_app/storage/__init__.py, src/todo_app/cli/__init__.py
- [x] T004 [P] Setup requirements.txt file with Python 3.13+ compatibility

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete
**Constitution Check**: Verify adherence to Correctness, Simplicity First, and Phase Isolation principles

Examples of foundational tasks (adjust based on your project):

- [x] T005 Create Todo model in src/todo_app/models/todo.py with id, description, completed fields
- [x] T006 [P] Create in-memory store in src/todo_app/storage/in_memory_store.py with todos dict and next_id counter
- [x] T007 [P] Create TodoService in src/todo_app/services/todo_service.py with core CRUD operations
- [x] T008 Create main application entry point in todo.py
- [x] T009 Setup argparse in main application for CLI command parsing

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel
**Phase Validation**: Verify current phase operates as independently functional system per Phase Isolation principle

---

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items via CLI with description

**Independent Test**: Can be fully tested by running the add command with a todo description and verifying it appears in the list of todos

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement Todo model validation in src/todo_app/models/todo.py (non-empty description, proper length)
- [x] T011 [P] [US1] Implement add_todo method in src/todo_app/services/todo_service.py
- [x] T012 [US1] Implement add operation in src/todo_app/storage/in_memory_store.py (add method)
- [x] T013 [US1] Add 'add' command to CLI parser in todo.py
- [x] T014 [US1] Implement CLI handler for add command in src/todo_app/cli/todo_cli.py
- [x] T015 [US1] Test add functionality: verify todo gets added with correct ID and pending status

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Enable users to see all their todos with completion status via CLI

**Independent Test**: Can be fully tested by adding todos and then running the list command to verify all todos are displayed correctly

### Implementation for User Story 2

- [x] T016 [P] [US2] Implement list_all method in src/todo_app/storage/in_memory_store.py
- [x] T017 [P] [US2] Implement get_all_todos method in src/todo_app/services/todo_service.py
- [x] T018 [US2] Add 'list' command to CLI parser in todo.py
- [x] T019 [US2] Implement CLI handler for list command in src/todo_app/cli/todo_cli.py with proper formatting ([ ] for pending, [x] for completed)
- [x] T020 [US2] Test list functionality: verify all todos display with correct format and status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Allow users to mark todos as complete or incomplete by ID

**Independent Test**: Can be fully tested by marking a todo as complete/incomplete and verifying the status changes in the list

### Implementation for User Story 3

- [x] T021 [P] [US3] Implement update method in src/todo_app/storage/in_memory_store.py
- [x] T022 [P] [US3] Implement mark_complete and mark_incomplete methods in src/todo_app/services/todo_service.py
- [x] T023 [US3] Add 'complete' command to CLI parser in todo.py
- [x] T024 [US3] Add 'incomplete' command to CLI parser in todo.py
- [x] T025 [US3] Implement CLI handlers for complete/incomplete commands in src/todo_app/cli/todo_cli.py
- [x] T026 [US3] Test complete/incomplete functionality: verify status changes correctly when commands are executed

**Checkpoint**: User Stories 1, 2, and 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo (Priority: P3)

**Goal**: Allow users to modify the description of an existing todo by ID

**Independent Test**: Can be fully tested by updating a todo's description and verifying the change appears in the list

### Implementation for User Story 4

- [x] T027 [P] [US4] Implement update_todo_description method in src/todo_app/services/todo_service.py
- [x] T028 [US4] Add 'update' command to CLI parser in todo.py with ID and new description parameters
- [x] T029 [US4] Implement CLI handler for update command in src/todo_app/cli/todo_cli.py
- [x] T030 [US4] Test update functionality: verify description changes correctly when update command is executed

**Checkpoint**: User Stories 1, 2, 3, and 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Allow users to remove a todo from their list by ID

**Independent Test**: Can be fully tested by deleting a todo and verifying it no longer appears in the list

### Implementation for User Story 5

- [x] T031 [P] [US5] Implement delete method in src/todo_app/storage/in_memory_store.py
- [x] T032 [P] [US5] Implement delete_todo method in src/todo_app/services/todo_service.py
- [x] T033 [US5] Add 'delete' command to CLI parser in todo.py with ID parameter
- [x] T034 [US5] Implement CLI handler for delete command in src/todo_app/cli/todo_cli.py
- [x] T035 [US5] Test delete functionality: verify todo is removed when delete command is executed

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Implement proper error handling for invalid IDs across all commands
- [x] T037 [P] Implement validation for empty descriptions across add and update commands
- [x] T038 Add comprehensive error messages following contract standards ("Error: " prefix)
- [x] T039 [P] Add documentation comments to all modules and functions
- [x] T040 Test edge cases: invalid IDs, empty descriptions, special characters
- [x] T041 Run quickstart validation to ensure all commands work as specified

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Constitution Compliance Dependencies

- **Phase Isolation Verification**: Each phase must be independently functional before proceeding
- **Simplicity First Check**: Verify no over-engineering beyond current phase requirements
- **Correctness Validation**: Ensure business logic remains accurate and predictable

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. **Constitution Check**: Verify Phase Isolation - system works independently
6. Deploy/demo if ready

### Phase-Based Delivery (Constitution Compliant)

1. Complete Setup + Foundational → Foundation ready with constitution compliance
2. Complete Phase I → Test independently → Validate in-memory console functionality
3. Add User Story 1 → Test independently → Deploy/Demo (Phase I MVP!)
4. Add User Story 2 → Test independently → Deploy/Demo (View functionality!)
5. Add User Story 3 → Test independently → Deploy/Demo (Complete/Incomplete!)
6. Add User Story 4 → Test independently → Deploy/Demo (Update functionality!)
7. Add User Story 5 → Test independently → Deploy/Demo (Delete functionality!)
8. Each phase adds value while maintaining independence per constitution

### Constitution Validation Points

- After each phase completion: Verify Phase Isolation principle
- Before each phase transition: Verify Simplicity First (no over-engineering)
- Throughout development: Verify Correctness (predictable business logic)
- At each checkpoint: Verify Developer Clarity (readable, documented code)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Todo)
   - Developer B: User Story 2 (View Todos)
   - Developer C: User Story 3 (Mark Complete/Incomplete)
   - Developer D: User Story 4 (Update Todo)
   - Developer E: User Story 5 (Delete Todo)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence