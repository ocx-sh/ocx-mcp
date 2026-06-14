"""Shared fixtures for the ocx-mcp acceptance-test suite.

The suite is a scaffold smoke gate while ocx-mcp has no MCP server yet: it
resolves the built binary and exercises `--version`. No registry is started.
When the server needs registry access, re-introduce the docker-compose
registry fixtures (helpers.start_registry / docker-compose.yml are kept for
that purpose).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

from src.helpers import PROJECT_ROOT
from src.runner import McpRunner


@pytest.fixture(scope="session")
def ocx_mcp_binary() -> Path:
    if env_path := os.environ.get("OCX_MCP_COMMAND"):
        path = Path(env_path)
    else:
        path = PROJECT_ROOT / "test" / "bin" / "ocx-mcp"
        if sys.platform == "win32" and not path.suffix:
            path = path.with_suffix(".exe")
    assert path.exists(), f"ocx-mcp binary not found at {path}"
    return path


@pytest.fixture()
def ocx_mcp(ocx_mcp_binary: Path) -> McpRunner:
    return McpRunner(ocx_mcp_binary)
