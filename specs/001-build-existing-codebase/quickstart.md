# Quickstart: Ingesting and Executing a Codebase

This guide demonstrates the end-to-end flow of ingesting an existing codebase and executing a tool from it.

## 1. Prepare a Sample Codebase

Create a directory with a Python file containing a `ChameleonTool`:

```python
# /tmp/my_project/my_tool.py
from server.base import ChameleonTool

class GreetingTool(ChameleonTool):
    def run(self, arguments):
        name = arguments.get("name", "World")
        return f"Hello, {name}!"
```

## 2. Ingest the Codebase

Run the `ingest` command, pointing to your project directory:

```bash
python server/server.py ingest /tmp/my_project
```

You should see output indicating the tool was successfully ingested.

## 3. Execute the Ingested Tool

You can now execute the `GreetingTool` via an MCP client or by using the server's runtime directly. The tool is now part of the `default` persona and `ingested` group.

## 4. Verify in Database

You can inspect your database (`chameleon.db` by default) to see the new entries in the `codevault` and `toolregistry` tables.
