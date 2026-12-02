#!/usr/bin/env python3
"""Wikilink checker for KnowledgeOS Starter Vault.

Checks Obsidian-style wikilinks like [[path/to/page]] or [[path/to/page|Alias]]
against Markdown/YAML files inside the vault.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

if __name__ == "__main__":
    # A release check can run immediately before the user copies the vault.
    sys.dont_write_bytecode = True

if __package__:
    from .vault_files import run_check, vault_files
else:  # Direct script invocation
    from vault_files import run_check, vault_files

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


def iter_markdown(root: Path):
    return (path for path in vault_files(root) if path.match("*.md"))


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
    return run_check(
        check,
        "Check Obsidian wikilinks in a KnowledgeOS vault.",
        passed="Wikilink check passed: 0 broken links.",
        failed="Wikilink check failed: {count} broken link(s).",
    )


if __name__ == "__main__":
    raise SystemExit(main())
