# c:\Users\cw171001\Projects\generic_database_mcp_server\server\ingestion.py
# This file will contain the core logic for the code ingestion feature.

import os
import ast
import hashlib
from typing import List, Dict, Any

from sqlmodel import Session

from models import CodeVault, ToolRegistry, ResourceRegistry
from base import ChameleonTool


def _is_valid_python_tool(file_path: str) -> bool:
    """
    Validates a Python file using AST to ensure it only contains safe top-level statements.
    """
    with open(file_path, "r") as f:
        content = f.read()
    
    try:
        tree = ast.parse(content)
        for node in tree.body:
            if not isinstance(node, (ast.Import, ast.ImportFrom, ast.ClassDef)):
                print(f"Validation failed for {file_path}: Found disallowed statement {type(node).__name__} at top level.")
                return False
    except SyntaxError as e:
        print(f"Syntax error in {file_path}: {e}")
        return False
    return True

def _is_valid_sql_tool(file_path: str) -> bool:
    """
    Validates a SQL file to ensure it contains a single, SELECT-only statement.
    """
    with open(file_path, "r") as f:
        content = f.read().strip()
    
    # Simple validation: check if it starts with SELECT and contains no other statement types
    if not content.lower().startswith("select"):
        return False
    if any(keyword in content.lower().split() for keyword in ["update", "delete", "insert", "drop", "create", "alter"]):
        return False
    if content.count(';') > 1:
        return False # Basic check for multiple statements
        
    return True


def ingest_codebase(
    path: str,
    session: Session,
    persona: str = "default",
    group: str = "ingested",
):
    """
    Scans a directory, validates files, and ingests them into the database.
    """
    for root, _, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, "rb") as f:
                content = f.read()
                sha256_hash = hashlib.sha256(content).hexdigest()

            # Add to CodeVault
            code_vault_entry = session.get(CodeVault, sha256_hash)
            if not code_vault_entry:
                code_vault_entry = CodeVault(sha256_hash=sha256_hash, code=content.decode('utf-8'))
                session.add(code_vault_entry)
                session.commit()

            if file.endswith(".py"):
                if _is_valid_python_tool(file_path):
                    # Logic to parse ChameleonTool classes and create ToolRegistry entries
                    with open(file_path, "r") as f:
                        source = f.read()
                    module = ast.parse(source)
                    for node in module.body:
                        if isinstance(node, ast.ClassDef):
                            for base in node.bases:
                                if isinstance(base, ast.Name) and base.id == 'ChameleonTool':
                                    tool_name = node.name
                                    tool_entry = ToolRegistry(
                                        name=tool_name,
                                        persona=persona,
                                        group=group,
                                        code_type="python",
                                        active_hash_ref=sha256_hash
                                    )
                                    session.add(tool_entry)
                                    session.commit()
                                    print(f"Ingested Python tool: {tool_name}")
                else:
                    print(f"Rejected Python file: {file_path}")
            elif file.endswith(".sql"):
                if _is_valid_sql_tool(file_path):
                    tool_name = os.path.splitext(file)[0]
                    tool_entry = ToolRegistry(
                        name=tool_name,
                        persona=persona,
                        group=group,
                        code_type="select",
                        active_hash_ref=sha256_hash
                    )
                    session.add(tool_entry)
                    session.commit()
                    print(f"Ingested SQL tool: {tool_name}")
                else:
                    print(f"Rejected SQL file: {file_path}")
            else:
                # Ingest as a static resource
                resource = ResourceRegistry(
                    name=os.path.splitext(file)[0],
                    content=content.decode('utf-8'),
                    persona=persona,
                    group=group,
                    is_static=True
                )
                session.add(resource)
                session.commit()



