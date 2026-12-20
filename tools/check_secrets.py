#!/usr/bin/env python3
"""Fail if secret material appears inside the repository tree."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "__pycache__", ".lake", "node_modules"}
FORBIDDEN_NAMES = {
    ".env",
    ".env.local",
    "secrets.env",
    "credentials.json",
    "service-account.json",
}
KEY_PATTERNS = (
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
    re.compile(r"GEMINI_API_KEY\s*=\s*['\"]?[A-Za-z0-9_\-]{16,}"),
    re.compile(r"GOOGLE_API_KEY\s*=\s*['\"]?[A-Za-z0-9_\-]{16,}"),
)


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file():
            files.append(path)
    return files


def main() -> int:
    problems: list[str] = []
    for path in iter_files():
        relative = path.relative_to(ROOT)
        if path.name in FORBIDDEN_NAMES or path.name.startswith(".env."):
            problems.append(f"secret file inside the repository: {relative}")
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".pyc"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for pattern in KEY_PATTERNS:
            if pattern.search(text):
                problems.append(f"possible secret value in {relative}")
                break
    if problems:
        print("check_secrets failed:", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        print("Keep keys outside the repository.", file=sys.stderr)
        return 1
    print("check_secrets: no secret files or live-looking keys in the repository")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
