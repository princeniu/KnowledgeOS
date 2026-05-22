#!/usr/bin/env python3
"""Privacy scanner for KnowledgeOS Starter Vault.

Scans Markdown/YAML/text files for likely private identifiers or secrets before publishing.
This script is intentionally conservative. Allowlist generic documentation language, but
flag user-specific names, absolute paths, credentials, and platform identifiers.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_PATTERNS = {
    "private_identity": r"Prince|princeniu|Zhuo\s*Niu|牛拙",
    "absolute_user_path": r"/Users/[^\s`'\"]+|C:\\\\Users\\\\[^\s`'\"]+|/home/[^\s`'\"]+",
    "platform_private_context": r"Telegram\s+(chat|user|id)|Discord\s+(server|user|id)|VPS\s+(host|ip)|ssh\s+[\w.-]+@",
    "credentials": r"(?i)(api[_-]?key|password|passwd|secret|token|seed phrase|private key)\s*[:=]\s*[^\s`]+",
    "env_assignment": r"(?i)^(export\s+)?[A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*\s*=\s*.+$",
}

# Public project references that are NOT private leaks.
# These patterns suppress findings when the flagged text is an intentional public URL or domain.
ALLOWLIST_PATTERNS = [
    r"github\.com/princeniu",          # public GitHub profile and repos
    r"princeniu\.com",                  # public portfolio domain
]

SCAN_EXTENSIONS = {".md", ".txt", ".yaml", ".yml", ".json", ".toml", ".py", ".sh", ""}
SKIP_DIRS = {".git", ".obsidian", "node_modules", ".cache", "dist", "build"}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in SCAN_EXTENSIONS:
            yield path


def scan(root: Path) -> list[str]:
    compiled = {name: re.compile(pattern) for name, pattern in DEFAULT_PATTERNS.items()}
    allowlist = [re.compile(p) for p in ALLOWLIST_PATTERNS]
    findings: list[str] = []
    self_path = Path(__file__).resolve()
    for path in iter_files(root):
        # Do not flag the scanner's own pattern definitions.
        if path.resolve() == self_path:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            for name, pattern in compiled.items():
                if pattern.search(line):
                    # Skip if this is an intentional public reference
                    if any(al.search(line) for al in allowlist):
                        continue
                    rel = path.relative_to(root)
                    findings.append(f"{rel}:{line_no}: [{name}] {line.strip()}")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a KnowledgeOS vault for private data before publishing.")
    parser.add_argument("root", nargs="?", default=".", help="Vault root to scan. Defaults to current directory.")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.exists():
        print(f"ERROR: root does not exist: {root}", file=sys.stderr)
        return 2

    findings = scan(root)
    if findings:
        print(f"Privacy scan failed: {len(findings)} finding(s).")
        for finding in findings:
            print(finding)
        return 1

    print("Privacy scan passed: 0 findings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
