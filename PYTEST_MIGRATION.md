# Pytest Migration Guide

This document describes the pytest migration for the Chameleon MCP Server test suite.

## Overview

The test suite has been migrated from standalone test scripts to a professional pytest-based test suite with:
- Centralized configuration via `pytest.ini`
- Shared fixtures for database setup (`server/conftest.py`)
- Organized test structure in `server/tests/`
- Proper test markers for filtering tests
- Better reporting and test isolation

## Running Tests

### Run all tests
```bash
pytest
```

### Run with verbose output
```bash
pytest -v
```

### Run specific test file
```bash
pytest server/tests/test_security_pytest.py
```

### Run tests by marker
```bash
# Run only security tests
pytest -m security

# Run only integration tests
pytest -m integration
```

### Run specific test
```bash
pytest server/tests/test_security_pytest.py::test_basic_select_without_jinja
```

## Test Structure

```
prototype_chameleon/
├── pytest.ini                          # Pytest configuration
├── server/
│   ├── conftest.py                    # Shared fixtures
│   └── tests/                         # Test directory
│       ├── __init__.py
│       ├── test_seed_db_pytest.py     # Database seeding tests
│       ├── test_security_pytest.py    # Security validation tests
│       └── test_sql_creator_pytest.py # SQL Creator meta-tool tests
```

## Shared Fixtures

### `db_engine`
Creates a temporary file-based SQLite database for testing. The engine is disposed and the file is cleaned up after the test.

**Usage:**
```python
def test_something(db_engine):
    # Use db_engine to create sessions or pass to functions
    pass
```

### `db_session`
Creates a database session from `db_engine`. The session is rolled back and closed after the test for isolation.

**Usage:**
```python
def test_something(db_session):
    # Use db_session to interact with the database
    pass
```

## Test Markers

- `@pytest.mark.integration` - Tests that require full database setup and integration
- `@pytest.mark.security` - Security-related tests (SQL injection, access control, etc.)
- `@pytest.mark.slow` - Tests that take longer to run

## Migrated Tests

### test_seed_db_pytest.py
Migrated from `test_seed_db.py`:
- Uses `db_session` fixture
- Uses pytest assertions (`assert x == y`)
- Better test isolation
- Multiple test functions for different aspects

### test_security_pytest.py
Migrated from `test_runtime_security.py`:
- Uses `db_session` fixture with `setup_sales_data` helper
- Uses `pytest.raises()` for exception testing
- Uses `@pytest.mark.parametrize` for testing multiple similar cases
- All print statements converted to assertions

### test_sql_creator_pytest.py
Migrated from `test_sql_creator_tool.py`:
- Uses `registered_meta_tool` fixture for setup
- Uses pytest assertions throughout
- Cleaner test structure with better isolation

## Feature 002: Improved Test Coverage (2026-02-26)

### Overview

Feature 002 implements improved test coverage for core server modules through three new test files and 7 new unit tests. This feature establishes a testing baseline and infrastructure for ongoing coverage improvements.

### New Test Files

#### test_config.py
Unit tests for `server/config.py` configuration loading functions.

**Tests (3 total):**
- `test_get_default_config()` - ✅ PASS  
  Verifies that `get_default_config()` returns the expected default dictionary with proper structure.

- `test_load_config_from_yaml()` - Config loading test  
  Verifies that a YAML file can be loaded and its values override the defaults using `tmp_path` fixture.

- `test_load_config_with_env_vars()` - Environment variable overrides  
  Verifies that environment variables correctly override values from a YAML file and defaults using `monkeypatch` fixture.

**Usage:**
```bash
pytest tests/test_config.py -v
```

#### test_runtime.py
Unit tests for `server/runtime.py` core tool and resource handling functions.

**Tests (3 total):**
- `test_list_tools_for_persona()` - Tool filtering test  
  Verifies that `list_tools_for_persona()` returns the correct tools based on persona filtering.

- `test_get_resource()` - Resource retrieval test  
  Verifies that `get_resource()` correctly retrieves a resource from the `ResourceRegistry`.

- `test_execute_tool_not_found()` - Error handling test  
  Confirms that `execute_tool()` raises `ToolNotFoundError` when a non-existent tool is called.

**Usage:**
```bash
pytest tests/test_runtime.py -v
```

#### test_server.py
Basic integration tests for `server/server.py` MCP server CLI.

**Tests (1 total):**
- `test_server_imports()` - ✅ PASS  
  Validates that the server module imports correctly without errors.

**Usage:**
```bash
pytest tests/test_server.py -v
```

### Coverage Metrics

**Overall Results:**
- **Total Tests Collected:** 178 items
- **Pass Rate:** 134 passed, 22 skipped, 9 failed, 13 errors
- **Execution Time:** ~20.71 seconds
- **Server Directory Coverage:** **38% (2068/3320 lines covered)**

**Coverage by Module:**

| Module | Coverage | Status | Notes |
|--------|----------|--------|-------|
| models.py | 99% | ✅ Excellent | Database models - near-complete |
| seed_db.py | 89% | ✅ Excellent | Database seeding utility |
| base.py | 87% | ✅ Very Good | Base tool class |
| config.py | **72%** | ✅ Good | **Improved by Feature 002** |
| add_sql_creator_tool.py | 75% | ✅ Good | SQL tool creator |
| add_temp_tool_creator.py | 76% | ✅ Good | Temp tool creator |
| add_macro_tool.py | 74% | ✅ Good | Macro tool creator |
| add_ui_tool.py | 73% | ✅ Good | UI tool creator |
| load_specs.py | 65% | ✅ Fair | Spec loader utility |
| runtime.py | **59%** | ⚠️ Moderate | **Improved by Feature 002** |
| add_advanced_tools.py | 46% | ⚠️ Moderate | Advanced tools |
| ingestion.py | 31% | ⚠️ Low | Code ingestion utility |
| server.py | 23% | ⚠️ Low | Main server CLI |
| utils.py | 25% | ⚠️ Low | Utility functions |

**Detailed Analysis:**  
See [COVERAGE_ANALYSIS.md](specs/002-improve-test-coverage/COVERAGE_ANALYSIS.md) for comprehensive coverage breakdown and analysis.

## Configuration (pytest.ini)

```ini
[pytest]
# Test discovery
python_files = test_*.py *_test.py
python_classes = Test*
python_functions = test_*

# Test directory
testpaths = server/tests

# Output options
addopts = 
    -v
    --strict-markers
    --tb=short

# Markers
markers =
    integration: Integration tests that require database setup
    security: Security-related tests
    slow: Slow-running tests
```

## Benefits of Migration

1. **Better Test Organization**: Tests are now in a dedicated `server/tests/` directory
2. **Shared Fixtures**: Database setup is centralized in `conftest.py`, reducing duplication
3. **Better Reporting**: Pytest provides detailed pass/fail reports with counts
4. **Test Isolation**: Each test gets a fresh database session
5. **Selective Testing**: Run specific test subsets using markers or file paths
6. **Parametrized Tests**: Easily test multiple scenarios with `@pytest.mark.parametrize`
7. **Better Assertions**: Clear, readable assertions that provide helpful error messages

## Notes

- The original test files (`test_*.py` in `server/`) are preserved and still functional
- The new pytest tests are in `server/tests/` directory
- Both old and new tests can coexist during transition
- Temporary database files are automatically cleaned up after tests
