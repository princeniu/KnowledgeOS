#!/usr/bin/env python3
"""Wikilink checker for KnowledgeOS Starter Vault.

Checks Obsidian-style wikilinks like [[path/to/page]] or [[path/to/page|Alias]]
against Markdown/YAML files inside the vault.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
SKIP_DIRS = {".git", ".obsidian", "node_modules", ".cache", "dist", "build"}


def iter_markdown(root: Path):
    for path in root.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def candidates_for(root: Path, source: Path, target: str) -> list[Path]:
    target = target.strip()
    if not target:
        return []

    suffixes = [""] if Path(target).suffix else [".md", ".yaml", ".yml"]
    paths: list[Path] = []

    # Vault-root path, preferred.
    for suffix in suffixes:
        paths.append(root / f"{target}{suffix}")

    # Same-directory fallback for local notes.
    for suffix in suffixes:
        paths.append(source.parent / f"{target}{suffix}")

    return paths


def check(root: Path) -> list[str]:
    broken: list[str] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if not any(candidate.exists() for candidate in candidates_for(root, path, target)):
                    rel = path.relative_to(root)
                    broken.append(f"{rel}:{line_no}: [[{target}]]")
    return broken


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Obsidian wikilinks in a KnowledgeOS vault.")
    parser.add_argument("root", nargs="?", default=".", help="Vault root to check. Defaults to current directory.")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.exists():
        print(f"ERROR: root does not exist: {root}", file=sys.stderr)
        return 2

    broken = check(root)
    if broken:
        print(f"Wikilink check failed: {len(broken)} broken link(s).")
        for item in broken:
            print(item)
        return 1

    print("Wikilink check passed: 0 broken links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
