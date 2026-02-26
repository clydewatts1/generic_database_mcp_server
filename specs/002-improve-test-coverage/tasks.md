# Tasks: Improve Test Coverage

**Input**: Design documents from `specs/002-improve-test-coverage/`
**Prerequisites**: plan.md, spec.md

**Tests**: This entire feature is about creating tests.

**Organization**: Tasks are grouped by the core module being tested.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: All tasks belong to US1.

---

## Phase 1: Setup (Create Test Files)

**Purpose**: Create the empty test files to house the new unit tests.

- [x] T001 [P] [US1] Create new test file `tests/test_config.py`.
- [x] T002 [P] [US1] Create new test file `tests/test_runtime.py`.
- [x] T003 [P] [US1] Create new test file `tests/test_server.py`.

---

## Phase 2: Implement Tests for `server/config.py`

**Purpose**: Add comprehensive unit tests for the configuration loading logic.

- [x] T004 [US1] In `tests/test_config.py`, write a test to verify that `get_default_config()` returns the expected default dictionary.
- [x] T005 [US1] In `tests/test_config.py`, write a test to verify that a YAML file can be loaded and its values override the defaults. (Use `tmp_path` fixture).
- [x] T006 [US1] In `tests/test_config.py`, write a test to verify that environment variables correctly override values from a YAML file and defaults. (Use `monkeypatch` fixture).

---

## Phase 3: Implement Tests for `server/runtime.py`

**Purpose**: Add unit tests for the core tool and resource handling functions.

- [x] T007 [US1] In `tests/test_runtime.py`, write a test for `list_tools_for_persona` to ensure it returns the correct tools based on persona.
- [x] T008 [US1] In `tests/test_runtime.py`, write a test for `get_resource` to verify it correctly retrieves a resource from the `ResourceRegistry`.
- [x] T009 [US1] In `tests/test_runtime.py`, write a test to confirm that `execute_tool` raises `ToolNotFoundError` when a non-existent tool is called.

---

## Phase 4: Implement Tests for `server/server.py`

**Purpose**: Add basic integration tests for the main CLI application.

- [x] T010 [US1] In `tests/test_server.py`, write a test using `typer.testing.CliRunner` to invoke the `run-server --help` command and verify it returns a successful exit code.
- [x] T011 [US1] In `tests/test_server.py`, write a test that mocks the `Server.serve()` method to verify that the `run-server` command attempts to start the server.

---

## Phase 5: Finalization

**Purpose**: Verify the work and measure success.

- [x] T012 Run the entire test suite with `pytest` to ensure all new and existing tests pass.
- [x] T013 Generate a test coverage report using `pytest --cov=server` and verify that the coverage percentage for the `server` directory has increased.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)** must be completed first.
- **Phases 2, 3, and 4** can be worked on in parallel after Phase 1 is complete.
- **Phase 5** is the final validation step.

### Parallel Opportunities

- The three setup tasks (T001, T002, T003) can be done in parallel.
- The implementation of tests for `config`, `runtime`, and `server` (Phases 2, 3, 4) can happen in parallel.
