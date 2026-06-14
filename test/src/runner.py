from __future__ import annotations

import os
import subprocess
from pathlib import Path


class McpRunner:
    """Wraps the ocx-mcp binary with a minimal, isolated environment.

    Each instance carries its own environment so tests never leak host
    state into the binary under test. The harness is intentionally tiny
    while ocx-mcp is a scaffold (only `--version` is exercised); it grows
    once the MCP server lands.
    """

    def __init__(self, binary: Path):
        self.binary = binary
        self.env: dict[str, str] = {
            "PATH": os.environ.get("PATH", ""),
            "HOME": os.environ.get("HOME", str(Path.home())),
        }
        # Windows needs these for subprocess spawning and executable resolution.
        for key in ("SYSTEMROOT", "TEMP", "TMP", "PATHEXT"):
            if key in os.environ:
                self.env[key] = os.environ[key]

    def run(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        """Run ocx-mcp with the given arguments."""
        result = subprocess.run(
            [str(self.binary), *args],
            capture_output=True,
            text=True,
            env=self.env,
        )
        if check and result.returncode != 0:
            raise AssertionError(
                f"ocx-mcp {' '.join(args)} failed (rc={result.returncode})\n"
                f"stdout: {result.stdout.strip()}\n"
                f"stderr: {result.stderr.strip()}"
            )
        return result
