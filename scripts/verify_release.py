"""Fail fast when a release candidate is missing required delivery artefacts."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "VERSION",
    "Dockerfile",
    "docker-compose.yml",
    ".github/workflows/ci.yml",
    "infrastructure/main.tf",
    "infrastructure/variables.tf",
    "infrastructure/outputs.tf",
    "tests/test_server.py",
    "README.md",
]


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        print("Release check failed. Missing artefacts:")
        for path in missing:
            print(f" - {path}")
        return 1

    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        print(f"Release check failed. VERSION is not semantic versioning: {version!r}")
        return 1

    print(f"Release candidate {version} contains all required assessment artefacts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
