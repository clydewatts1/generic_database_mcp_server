import pytest
import sys
import os
from sqlmodel import Session

# Add server to path  
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'server'))

from runtime import list_tools_for_persona, get_resource, execute_tool, ToolNotFoundError
from models import ToolRegistry, ResourceRegistry, CodeVault
from common.hash_utils import compute_hash

@pytest.fixture
def setup_tools_and_resources(db_session: Session):
    """Fixture to populate the database with sample tools and resources."""
    # Tool 1 for 'default' persona
    code1 = "class ToolOne(ChameleonTool): pass"
    hash1 = compute_hash(code1)
    db_session.add(CodeVault(hash=hash1, code=code1))
    db_session.add(ToolRegistry(name="ToolOne", persona="default", code_hash_ref=hash1, code_type="python", group="test"))

    # Tool 2 for 'developer' persona
    code2 = "class ToolTwo(ChameleonTool): pass"
    hash2 = compute_hash(code2)
    db_session.add(CodeVault(hash=hash2, code=code2))
    db_session.add(ToolRegistry(name="ToolTwo", persona="developer", code_hash_ref=hash2, code_type="python", group="test"))

    # Resource 1 for 'default' persona
    db_session.add(ResourceRegistry(name="ResourceOne", persona="default", content="content1", group="test"))

    db_session.commit()
    return db_session

def test_list_tools_for_persona(setup_tools_and_resources: Session):
    """
    Tests that list_tools_for_persona returns the correct tools based on persona.
    """
    session = setup_tools_and_resources
    
    default_tools = list_tools_for_persona(session, "default")
    assert len(default_tools) >= 1
    assert any(t.name == "ToolOne" for t in default_tools)

    developer_tools = list_tools_for_persona(session, "developer")
    assert len(developer_tools) >= 1
    assert any(t.name == "ToolTwo" for t in developer_tools)

def test_get_resource(setup_tools_and_resources: Session):
    """
    Tests that get_resource correctly retrieves a resource from the ResourceRegistry.
    """
    session = setup_tools_and_resources
    
    resource = get_resource(session, "ResourceOne", "default")
    assert resource is not None
    assert resource.name == "ResourceOne"

def test_execute_tool_not_found(db_session: Session):
    """
    Tests that execute_tool raises ToolNotFoundError when a non-existent tool is called.
    """
    with pytest.raises(ToolNotFoundError):
        execute_tool(db_session, "non_existent_tool", "default", {})

