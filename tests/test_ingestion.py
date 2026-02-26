# c:\Users\cw171001\Projects\generic_database_mcp_server\tests\test_ingestion.py
import pytest
from sqlmodel import Session
import sys
import os

# Add server to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'server'))

try:
    from typer.testing import CliRunner
    HAS_TYPER = True
except ImportError:
    HAS_TYPER = False
    CliRunner = None

from models import ToolRegistry, CodeVault, ResourceRegistry

if HAS_TYPER:
    from server import cli_app
    runner = CliRunner()
else:
    cli_app = None
    runner = None

pytestmark = pytest.mark.skipif(not HAS_TYPER, reason="typer not installed")


def test_ingest_valid_chameleon_tool(db_session: Session, tmp_path):
    """
    Tests that a valid ChameleonTool is ingested correctly.
    """
    # Setup a dummy tool file
    tool_code = """
from server.base import ChameleonTool

class MyTestTool(ChameleonTool):
    def run(self, arguments):
        return "Hello"
"""
    tool_file = tmp_path / "my_test_tool.py"
    tool_file.write_text(tool_code)

    result = runner.invoke(cli_app, ["ingest", str(tmp_path)])
    assert result.exit_code == 0
    assert "Ingestion complete" in result.stdout

    # Verify the tool is in the database
    tool = db_session.query(ToolRegistry).filter(ToolRegistry.name == "MyTestTool").first()
    assert tool is not None
    assert tool.code_type == "python"


def test_ingest_python_with_toplevel_code_is_rejected(db_session: Session, tmp_path):
    """
    Tests that a Python file with top-level executable code is rejected.
    """
    # Setup a dummy file with top-level code
    bad_code = """
print("This should not be executed during import")
"""
    bad_file = tmp_path / "bad_file.py"
    bad_file.write_text(bad_code)

    result = runner.invoke(cli_app, ["ingest", str(tmp_path)])
    assert result.exit_code == 0  # The command should complete
    # Check for a log message indicating rejection (to be implemented)

    # Verify the file was not ingested as a tool
    tools = db_session.query(ToolRegistry).all()
    assert len(tools) == 0


def test_ingest_valid_sql_file(db_session: Session, tmp_path):
    """
    Tests that a valid .sql file is ingested as a 'select' tool.
    """
    sql_code = "SELECT * FROM users WHERE id = :user_id;"
    sql_file = tmp_path / "get_user.sql"
    sql_file.write_text(sql_code)

    result = runner.invoke(cli_app, ["ingest", str(tmp_path)])
    assert result.exit_code == 0
    assert "Ingestion complete" in result.stdout

    # Verify the tool is in the database
    tool = db_session.query(ToolRegistry).filter(ToolRegistry.name == "get_user").first()
    assert tool is not None
    assert tool.code_type == "select"


def test_ingest_invalid_sql_file_is_rejected(db_session: Session, tmp_path):
    """
    Tests that an invalid .sql file (e.g., containing UPDATE) is rejected.
    """
    bad_sql = "UPDATE users SET name = 'test' WHERE id = 1;"
    bad_sql_file = tmp_path / "update_user.sql"
    bad_sql_file.write_text(bad_sql)

    result = runner.invoke(cli_app, ["ingest", str(tmp_path)])
    assert result.exit_code == 0
    # Check for a log message indicating rejection (to be implemented)

    # Verify the file was not ingested as a tool
    tool = db_session.query(ToolRegistry).filter(ToolRegistry.name == "update_user").first()
    assert tool is None


def test_execution_of_ingested_tool_is_logged(db_session: Session, tmp_path):
    """
    Tests that a successful execution of an ingested tool is logged in ExecutionLog.
    """
    # This test will require more setup, including a way to run the server
    # and execute a tool. For now, it's a placeholder.
    pass


def test_failed_execution_of_ingested_tool_is_logged(db_session: Session, tmp_path):
    """
    Tests that a failed execution of an ingested tool logs the full traceback in ExecutionLog.
    """
    # This test will also require the server to be running.
    pass


def test_ingested_tools_are_assigned_correct_persona_and_group(db_session: Session, tmp_path):
    """
    Tests that ingested tools are assigned the correct default or specified persona and group.
    """
    # Setup a dummy tool file
    tool_code = """
from server.base import ChameleonTool

class MyGroupedTool(ChameleonTool):
    def run(self, arguments):
        return "Hello"
"""
    tool_file = tmp_path / "my_grouped_tool.py"
    tool_file.write_text(tool_code)

    # Test with custom persona and group
    result = runner.invoke(cli_app, ["ingest", str(tmp_path), "--persona", "test_persona", "--group", "test_group"])
    assert result.exit_code == 0

    tool = db_session.query(ToolRegistry).filter(ToolRegistry.name == "MyGroupedTool").first()
    assert tool is not None
    assert tool.persona == "test_persona"
    assert tool.group == "test_group"
