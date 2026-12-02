"""Input boundary shared by the read-only vault checks."""
import argparse
import os
from pathlib import Path


SKIP_NAMES = {".git", ".obsidian", "node_modules", ".cache", "dist", "build"}


def vault_root(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("root", nargs="?", default=".", help="Vault root (default: current directory).")
    root = Path(parser.parse_args().root).expanduser().resolve()
    if not root.exists():
        parser.exit(2, f"ERROR: root does not exist: {root}\n")
    if not root.is_dir():
        parser.exit(2, f"ERROR: root is not a directory: {root}\n")
    return root


def vault_files(root, extensions):
    for directory, subdirs, filenames in os.walk(root):
        subdirs[:] = sorted(name for name in subdirs if name not in SKIP_NAMES)
        for name in sorted(filenames):
            path = Path(directory) / name
            if name not in SKIP_NAMES and path.suffix in extensions and path.is_file():
                yield path
