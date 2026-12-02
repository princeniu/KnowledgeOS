#!/usr/bin/env python3
"""Privacy scanner for KnowledgeOS Starter Vault.

Scans Markdown/YAML/text files for likely private identifiers or secrets before publishing.
This script is intentionally conservative. Allowlist generic documentation language, but
flag user-specific names, absolute paths, credentials, and platform identifiers.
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

DEFAULT_PATTERNS = {
    "private_identity": r"Prince|princeniu|Zhuo\s*Niu|牛拙",
    "absolute_user_path": r"/Users/[^\s`'\"]+|C:\\\\Users\\\\[^\s`'\"]+|/home/[^\s`'\"]+",
    "platform_private_context": r"Telegram\s+(chat|user|id)|Discord\s+(server|user|id)|VPS\s+(host|ip)|ssh\s+[\w.-]+@",
    "credentials": r"(?i)(api[_-]?key|password|passwd|secret|token|seed phrase|private key)\s*[:=]\s*[^\s`]+",
    "env_assignment": r"(?i)^(export\s+)?[A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*\s*=\s*.+$",
}

# Exempt only the account/domain text when checking for private identities.
PUBLIC_REFERENCES = re.compile(
    r"https://img\.shields\.io/badge/Case_Study-princeniu\.com-gold(?![\w-])|"
    r"(?<![\w.@/-])(?:https?://)?(?:github\.com/princeniu(?![\w-])|princeniu\.com(?![\w-]|\.[\w-]))"
)

SCAN_EXTENSIONS = {".md", ".txt", ".yaml", ".yml", ".json", ".toml", ".py", ".sh", ""}


def iter_files(root: Path):
    return (path for path in vault_files(root) if path.suffix in SCAN_EXTENSIONS)


def scan(root: Path) -> list[str]:
    compiled = {name: re.compile(pattern) for name, pattern in DEFAULT_PATTERNS.items()}
    findings: list[str] = []
    self_path = Path(__file__).resolve()
    for path in iter_files(root):
        # Do not flag the scanner's own pattern definitions.
        if path.resolve() == self_path:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Older vaults may contain text in the host's default encoding.
            text = path.read_text(errors="ignore")
        for line_no, line in enumerate(text.splitlines(), 1):
            for name, pattern in compiled.items():
                subject = PUBLIC_REFERENCES.sub(" ", line) if name == "private_identity" else line
                if pattern.search(subject):
                    rel = path.relative_to(root)
                    findings.append(f"{rel}:{line_no}: [{name}] {line.strip()}")
    return findings


def main() -> int:
    return run_check(
        scan,
        "Scan a KnowledgeOS vault for private data before publishing.",
        passed="Privacy scan passed: 0 findings.",
        failed="Privacy scan failed: {count} finding(s).",
    )


if __name__ == "__main__":
    raise SystemExit(main())
