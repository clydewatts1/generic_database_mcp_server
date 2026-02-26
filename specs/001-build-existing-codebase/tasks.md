---
description: "Task list for feature 'Ingest Existing Codebase'"
---

# Tasks: Ingest Existing Codebase

**Input**: Design documents from `specs/001-build-existing-codebase/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Test tasks are included as this feature requires robust validation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Paths assume the existing single-project structure of `prototype_chameleon`.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare the environment for the new ingestion feature.

- [x] T001 Create a new module for the ingestion logic in `server/ingestion.py`.
- [x] T002 [P] Add `typer` to `server/requirements.txt` for the new CLI command.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [x] T003 Add a new CLI command `ingest` to `server/server.py` using `typer`.
- [x] T004 Implement basic directory scanning logic in `server/ingestion.py` to find Python and SQL files.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Ingest Codebase into Database Registry (Priority: P1) 🎯 MVP

**Goal**: Ingest an existing codebase into the Chameleon database registry so that it can be dynamically interacted with, executed, and modified using the MCP server.

**Independent Test**: Can be fully tested by providing a path to a sample Python project and verifying that its files are correctly parsed, validated, and stored in the `CodeVault` and `ToolRegistry` tables.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T005 [P] [US1] Create test file `tests/test_ingestion.py`.
- [x] T006 [US1] Write a test in `tests/test_ingestion.py` to verify a valid `ChameleonTool` is ingested correctly.
- [x] T007 [US1] Write a test in `tests/test_ingestion.py` to verify a Python file with top-level executable code is rejected.
- [x] T008 [US1] Write a test in `tests/test_ingestion.py` to verify a valid `.sql` file is ingested as a `select` tool.
- [x] T009 [US1] Write a test in `tests/test_ingestion.py` to verify an invalid `.sql` file (e.g., containing `UPDATE`) is rejected.

### Implementation for User Story 1

- [x] T010 [US1] Implement code validation using AST in `server/ingestion.py` to enforce that only imports and class definitions are at the top level for Python files.
- [x] T011 [US1] Implement SQL validation in `server/ingestion.py` to ensure `.sql` files contain a single, `SELECT`-only statement.
- [x] T012 [US1] Implement SHA-256 hashing for file content in `server/ingestion.py`.
- [x] T013 [US1] Implement logic to add valid code to the `CodeVault` in `server/ingestion.py`.
- [x] T014 [US1] Implement logic to parse `ChameleonTool` classes and create `ToolRegistry` entries in `server/ingestion.py`.
- [x] T015 [US1] Implement logic to create `ToolRegistry` entries for valid `.sql` files with `code_type='select'`.
- [x] T016 [US1] Implement logic to ingest non-tool files as static resources into the `ResourceRegistry` in `server/ingestion.py`.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - Execute Ingested Tools with Audit Logging (Priority: P2)

**Goal**: Execute the newly ingested tools and have their execution fully logged to enable diagnosis and self-healing.

**Independent Test**: Can be fully tested by executing an ingested tool that intentionally raises an exception and verifying that the `ExecutionLog` captures the full Python traceback.

### Tests for User Story 2 ⚠️

- [x] T017 [US2] Write a test in `tests/test_ingestion.py` to verify a successful execution of an ingested tool is logged in `ExecutionLog`.
- [x] T018 [US2] Write a test in `tests/test_ingestion.py` to verify a failed execution of an ingested tool logs the full traceback in `ExecutionLog`.

### Implementation for User Story 2

- [x] T019 [US2] Ensure the existing `execute_tool` function in `server/runtime.py` correctly handles tools ingested into the database.
- [x] T020 [US2] Verify that the `ExecutionLog` model in `server/models.py` captures all necessary information (arguments, success/failure, traceback).

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently.

---

## Phase 5: User Story 3 - Organize Ingested Code by Persona and Group (Priority: P3)

**Goal**: Automatically categorize the ingested codebase into logical groups and assign them to specific personas.

**Independent Test**: Can be fully tested by verifying that ingested tools have default or specified `group` and `persona` attributes in the `ToolRegistry`.

### Tests for User Story 3 ⚠️

- [x] T021 [US3] Write a test in `tests/test_ingestion.py` to verify that ingested tools are assigned the correct default persona and group.

### Implementation for User Story 3

- [x] T022 [US3] Implement logic in `server/ingestion.py` to extract `persona` and `group` from file paths or metadata.
- [x] T023 [US3] Implement logic to apply default `persona` and `group` if not specified.

---

## Phase 6: Finalization

**Purpose**: Documentation and cleanup.

- [x] T024 [P] Update `README.md` with instructions for the new `ingest` command.
- [x] T025 [P] Add a `quickstart.md` guide in `specs/001-build-existing-codebase/` demonstrating the end-to-end ingestion and execution flow.

---

## Phase 7: Remediation (Analysis Report Findings)

**Purpose**: Address critical gaps identified in the post-implementation analysis report.

### User Story 4: Constitution Alignment & Edge Case Handling (Priority: P0)

**Goal**: Ensure the `ingest` feature fully complies with the project constitution and gracefully handles known edge cases.

**Independent Test**: Can be tested by running the new `system_verify_tool` and by attempting to ingest duplicate tools.

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T026 [P] [US4] Write a test in `tests/test_ingestion.py` to verify that ingesting a tool with a duplicate name fails with a specific error.
- [ ] T027 [P] [US4] Write a test in `tests/test_ingestion.py` to verify that ingesting a tool with a duplicate content hash (but different name) is handled correctly (e.g., reuses `CodeVault` entry).

### Implementation for User Story 4

- [ ] T028 [US4] Modify the ingestion logic in `server/ingestion.py` to check for existing tool names and content hashes in the database before inserting new records.
- [ ] T029 [P] [US4] Create a new YAML specification file `server/verify_ingest.yml` for the `system_verify_tool`.
- [ ] T030 [US4] In `server/verify_ingest.yml`, define a `system_verify_tool` named `verify_ingest_command` that uses the `ingest` command to process a sample directory and asserts that the correct tools are created in the database.
- [ ] T031 [US4] Add a step to the `quickstart.md` in `specs/001-build-existing-codebase/` on how to load and run the new verification tool using `load_specs.py`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phase 3-5)**: Depend on Foundational.
- **Polish (Phase 6)**: Depends on all user stories.

### User Story Dependencies

- **US1, US2, US3**: Can be developed in parallel after the Foundational phase is complete.

### Parallel Opportunities

- **T002** can run in parallel with **T001**.
- Within each user story, test creation can be done in parallel with implementation.
- The three user stories can be implemented in parallel by different developers.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently.

### Incremental Delivery

1. Complete Setup + Foundational.
2. Add User Story 1 → Test independently.
3. Add User Story 2 → Test independently.
4. Add User Story 3 → Test independently.
5. Each story adds value without breaking previous stories.
