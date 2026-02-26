<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0 (Initial Ratification)
- Modified principles: N/A (New)
- Added sections: Core Principles, Architecture & Configuration, Development Workflow, Governance
- Removed sections: N/A
- Templates requiring updates: 
  - .specify/templates/plan-template.md (✅ updated)
  - .specify/templates/spec-template.md (✅ updated)
  - .specify/templates/tasks-template.md (✅ updated)
- Follow-up TODOs: None
-->
# Prototype Chameleon Constitution

## Core Principles

### I. Dynamic & Self-Modifying Architecture
Tools, resources, and prompts MUST be stored in a database-backed registry rather than static files. The system MUST empower autonomous AI agents to dynamically create and evolve their capabilities (e.g., creating new SQL tools) at runtime. Code execution MUST be secure, utilizing AST-based validation and SHA-256 hash integrity checks.

### II. AI Self-Healing & Observability
The system MUST implement a "Black Box" recorder pattern. Every tool execution MUST be logged in the `ExecutionLog` table, capturing full Python tracebacks for any failures. This deep execution audit trail is required to enable AI self-healing workflows, allowing agents to diagnose bugs and patch their own tools autonomously.

### III. Security & Safe Execution (NON-NEGOTIABLE)
Security is paramount due to the use of `exec()` for running code from the database. 
- All Python tools MUST inherit from the `ChameleonTool` base class.
- Only imports and class definitions are allowed at the top level of Python tools (enforced via AST validation).
- SQL tools MUST use Jinja2 exclusively for conditional SQL structure and SQLAlchemy parameter binding (`:param_name`) for all values to prevent SQL injection.

### IV. Database Agnosticism
The system MUST be built on SQLModel and SQLAlchemy. It MUST support seamless deployment across different database backends (SQLite, PostgreSQL, MySQL, Teradata,etc.) without requiring code changes.

### V. Test-Driven & Quality Control
All new features and tools MUST be tested using `pytest`. The `system_verify_tool` MUST be used to build confidence via in-manual verification examples. Integration tests are required for database interactions, tool execution, and security validations.

## Architecture & Configuration

- **Hierarchical Configuration**: The project MUST use a hierarchical configuration system prioritizing Command-line arguments > YAML config file > Environment variables > Default values.
- **YAML Definitions**: Tools, resources, and prompts MUST be definable in human-readable YAML format (e.g., `specs.yaml`) for easy loading and exporting.
- **Persona-Based Filtering**: The system MUST support persona-based filtering to expose different toolsets to different contexts or agents.
- **Group Organization**: Tools, resources, and prompts MUST be organized into logical groups (e.g., `utility`, `system`) with automatic namespacing.

## Development Workflow

- **Code Standards**: All Python code MUST follow PEP 8 style guidelines, use Python 3.12+ features, and include type hints where appropriate.
- **Database Models**: All database models MUST use SQLModel (combining SQLAlchemy and Pydantic).
- **Schema Changes**: Any changes to the database schema MUST consider migration paths for existing databases to prevent data loss or corruption.
- **Testing**: Tests MUST be placed in `server/tests/` and utilize shared fixtures from `server/conftest.py`. Appropriate test markers (`@pytest.mark.integration`, `@pytest.mark.security`) MUST be used.

## Governance

This constitution supersedes all other practices for the Prototype Chameleon project. 
- Amendments to this constitution require documentation, approval, and a version bump according to semantic versioning rules.
- All Pull Requests and code reviews MUST verify compliance with these principles.
- Developers MUST refer to `server/README.md`, `server/SQL_CREATOR_TOOL_README.md`, and other specific documentation files for runtime development guidance.

**Version**: 1.0.0 | **Ratified**: 2026-02-25 | **Last Amended**: 2026-02-25
