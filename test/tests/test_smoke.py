"""Scaffold smoke test: the ocx-mcp binary builds, runs, and reports its version."""
from __future__ import annotations

from src.runner import McpRunner


def test_version_runs(ocx_mcp: McpRunner) -> None:
    result = ocx_mcp.run("--version")
    assert result.returncode == 0
    assert "ocx-mcp" in result.stdout


def test_version_reports_crate_version(ocx_mcp: McpRunner) -> None:
    result = ocx_mcp.run("--version")
    assert "0.1.0" in result.stdout
