"""Developer command runner for Micro-IA Factory Controller."""

from __future__ import annotations

import argparse
import subprocess
import sys


def run_command(args: list[str]) -> int:
    """Run a command and return its process exit code."""

    completed = subprocess.run(args, check=False)
    return completed.returncode


def command_for(name: str) -> list[str]:
    """Return the subprocess command for a developer task."""

    commands = {
        "lint": [sys.executable, "-m", "ruff", "check", "."],
        "test": [sys.executable, "-m", "pytest"],
        "build": [sys.executable, "-m", "compileall", "gateway", "tests", "scripts"],
        "run": [
            sys.executable,
            "-m",
            "uvicorn",
            "gateway.app.main:app",
            "--host",
            "0.0.0.0",
            "--port",
            "8000",
            "--reload",
        ],
    }
    return commands[name]


def main() -> int:
    parser = argparse.ArgumentParser(description="Run project developer commands.")
    parser.add_argument("command", choices=["lint", "test", "build", "run"])
    args = parser.parse_args()
    return run_command(command_for(args.command))


if __name__ == "__main__":
    raise SystemExit(main())