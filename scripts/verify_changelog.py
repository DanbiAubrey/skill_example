#!/usr/bin/env python3
"""Deterministic structural check used by ampopt's `verifier` tier.

Runs without the agent (command-backed task). Validates that the repo's
release bookkeeping is well-formed:

  - VERSION holds a valid semver (X.Y.Z)
  - CHANGELOG.md has an `## [Unreleased]` section
  - CHANGELOG.md has at least one released `## [X.Y.Z] - YYYY-MM-DD` section

Prints `OK` and exits 0 on success; prints the failure and exits 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        print(f"FAIL: VERSION is not semver: {version!r}")
        return 1

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if "## [Unreleased]" not in changelog:
        print("FAIL: CHANGELOG.md is missing the '## [Unreleased]' section")
        return 1
    if not re.search(r"^## \[\d+\.\d+\.\d+\] - \d{4}-\d{2}-\d{2}", changelog, re.MULTILINE):
        print("FAIL: CHANGELOG.md has no released '## [X.Y.Z] - YYYY-MM-DD' section")
        return 1

    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
