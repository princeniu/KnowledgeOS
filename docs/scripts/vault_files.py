"""Filesystem and command-line boundary for the read-only vault checks."""
import argparse
import os
from pathlib import Path
import sys


SKIP_NAMES = {".git", ".obsidian", "node_modules", ".cache", "dist", "build"}


def run_check(check, description, passed, failed):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("root", nargs="?", default=".", help="Vault root (default: current directory).")
    root = Path(parser.parse_args().root).expanduser().resolve()
    if not root.exists():
        print(f"ERROR: root does not exist: {root}", file=sys.stderr)
        return 2
    if not root.is_dir():
        print(f"ERROR: root is not a directory: {root}", file=sys.stderr)
        return 2
    try:
        findings = check(root)
    except OSError as error:
        print(f"ERROR: could not finish checking {root}: {error}", file=sys.stderr)
        return 2
    if findings:
        print(failed.format(count=len(findings)))
        for finding in findings:
            print(finding)
        return 1
    print(passed)
    return 0


def _raise_walk_error(error):
    raise error


def vault_files(root):
    for directory, subdirs, filenames in os.walk(root, onerror=_raise_walk_error):
        subdirs[:] = sorted(name for name in subdirs if name not in SKIP_NAMES)
        for name in sorted(filenames):
            path = Path(directory) / name
            if name not in SKIP_NAMES and path.is_file():
                yield path
