# Implementation Plan: Ingest Existing Codebase

**Branch**: `001-build-existing-codebase` | **Date**: 2026-02-25 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-build-existing-codebase/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

This feature introduces a new `ingest` CLI command to scan an existing codebase and load its contents into the Chameleon database. The primary goal is to transition static code into a dynamic, database-backed architecture where it can be executed and managed by an AI agent. The process involves validating Python and SQL files against constitutional security rules, hashing them for integrity, and populating the `CodeVault`, `ToolRegistry`, and `ResourceRegistry` tables.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: SQLModel, SQLAlchemy, Typer, Pytest
**Storage**: SQLite (default), PostgreSQL, MySQL, or any SQLAlchemy-supported backend
**Testing**: pytest
**Target Platform**: Cross-platform (Windows, macOS, Linux)
**Project Type**: MCP Server (library/cli/web-service)
**Performance Goals**: Ingestion of 100 files in under 10 seconds.
**Constraints**: Adherence to the project constitution.
**Scale/Scope**: Local server development and testing.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Dynamic Architecture**: Are tools/resources/prompts stored in the database registry?
- [x] **AI Self-Healing**: Is execution logging with full tracebacks implemented?
- [x] **Security**: Do Python tools inherit from `ChameleonTool`? Are SQL tools using Jinja2 + SQLAlchemy parameter binding?
- [x] **Database Agnosticism**: Is SQLModel/SQLAlchemy used without database-specific code?
- [x] **Testing**: Are pytest tests and `system_verify_tool` examples included?

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

**Structure Decision**: The feature will be implemented within the existing `server` and `tests` directories. A new module, `server/ingestion.py`, will be created to house the core ingestion logic. The CLI command will be integrated into `server/server.py`. Tests will be located in `tests/test_ingestion.py`.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
