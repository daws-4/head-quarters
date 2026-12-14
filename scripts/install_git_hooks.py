#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ".githooks"

def current_hooks_path() -> str:
    result = subprocess.run(
        ["git", "config", "--local", "--get", "core.hooksPath"],
        cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
    )
    return result.stdout.strip() if result.returncode == 0 else ""

def main() -> int:
    check = "--check" in sys.argv
    current = current_hooks_path()
    if check:
        if current == EXPECTED:
            print(f"GIT HOOKS: PASS ({EXPECTED})")
            return 0
        print(
            f"GIT HOOKS: NOT INSTALLED (expected core.hooksPath={EXPECTED!r}, found {current!r})",
            file=sys.stderr,
        )
        print("Run: python3 scripts/install_git_hooks.py", file=sys.stderr)
        return 1

    subprocess.check_call(
        ["git", "config", "--local", "core.hooksPath", EXPECTED],
        cwd=ROOT,
    )
    print(f"Configured core.hooksPath={EXPECTED}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
