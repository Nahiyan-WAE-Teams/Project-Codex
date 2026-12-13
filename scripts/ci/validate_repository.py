#!/usr/bin/env python3
"""Dependency-free structural checks for the PROJECT CODEX repository."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
REQUIRED_FILES = [
    "AGENTS.md",
    "PLANS.md",
    "GOALS.md",
    "GAME_DESIGN.md",
    "TECHNICAL_ARCHITECTURE.md",
    "BUILD_LOG.md",
    "progress/DECISIONS.md",
]


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"Missing required file: {relative}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"Required file is empty: {relative}")

    plan_dir = ROOT / "plans"
    plan_names = [path.name for path in plan_dir.glob("*.md")] if plan_dir.is_dir() else []
    for number in range(11):
        prefix = f"{number:02d}-"
        if not any(name.startswith(prefix) for name in plan_names):
            errors.append(f"Missing phase plan beginning with: plans/{prefix}")

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"::error::{error}")
        return 1

    print(f"Repository validation passed: {len(REQUIRED_FILES)} required documents and 11 phase plans.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
