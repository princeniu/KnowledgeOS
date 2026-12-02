"""Exercise the two release commands with synthetic vaults."""
from contextlib import redirect_stderr, redirect_stdout
import errno
from io import StringIO
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from docs.scripts import check_wikilinks, privacy_scan


SCRIPTS = Path(__file__).resolve().parents[1] / "docs" / "scripts"
LINKS = "check_wikilinks.py"
PRIVACY = "privacy_scan.py"


def run_check(script, root, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args],
                          cwd=root, capture_output=True, text=True, check=False)


class VaultChecks(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_documented_commands_and_resolution(self):
        self.write("notes/A.md", "[[Root#Head|label]] [[local]] [[config.yaml]] [[missing]]")
        self.write("Root.md", "")
        self.write("notes/local.yml", "")
        self.write("config.yaml", "")
        result = run_check(LINKS, self.root)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "Wikilink check failed: 1 broken link(s).\n"
                         f"{Path('notes/A.md')}:1: [[missing]]\n")
        self.write("missing.md", "")
        self.assertEqual(run_check(LINKS, self.root, ".").stdout,
                         "Wikilink check passed: 0 broken links.\n")
        self.assertEqual(run_check(PRIVACY, self.root).stdout, "Privacy scan passed: 0 findings.\n")

    def test_markdown_matching_follows_host_path_rules(self):
        self.write("notes/UPPER.MD", "[[missing]]")
        self.assertEqual(run_check(LINKS, self.root).returncode,
                         int(Path("UPPER.MD").match("*.md")))

    def test_scan_types_and_exclusions(self):
        marker = "pass" + "word: synthetic"
        for name in ("config.toml", "notes/NOTICE", "skip.csv", ".git/info",
                     ".obsidian/x.md", "node_modules/x.md", ".cache/x.md", "dist/x.md", "build/x.md"):
            self.write(name, f"[[missing]] {marker}")
        result = run_check(PRIVACY, self.root)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(set(result.stdout.splitlines()[1:]), {
            f"{Path(name)}:1: [credentials] [[missing]] {marker}" for name in ("config.toml", "notes/NOTICE")
        })
        self.assertEqual(run_check(LINKS, self.root).returncode, 0)

    def test_public_reference_allows_only_its_own_identity(self):
        account = "prince" + "niu"
        public = "https://github.com/" + account + "/KnowledgeOS"
        marker = "pass" + "word: example"
        self.write("page.md", f"{public}\n{public} {marker}\n{account} {public}\n")
        result = run_check(PRIVACY, self.root)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.splitlines(), [
            "Privacy scan failed: 2 finding(s).",
            f"page.md:2: [credentials] {public} {marker}",
            f"page.md:3: [private_identity] {account} {public}",
        ])

    def test_domain_punctuation(self):
        domain = "prince" + "niu.com"
        self.write("notes.md", f"See https://{domain}.\nhttps://{domain}.example")
        result = run_check(PRIVACY, self.root)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.splitlines(), [
            "Privacy scan failed: 1 finding(s).",
            f"notes.md:2: [private_identity] https://{domain}.example",
        ])

    def test_legacy_host_encoding_preserves_the_diagnostic_text(self):
        marker = "pass" + "word: 演示"
        (self.root / "old.txt").write_bytes(marker.encode("gbk"))
        original = Path.read_text

        def read_with_host_default(path, encoding=None, **kwargs):
            return original(path, encoding=encoding or "gbk", **kwargs)

        with patch.object(Path, "read_text", read_with_host_default):
            self.assertEqual(privacy_scan.scan(self.root), [f"old.txt:1: [credentials] {marker}"])

    def test_io_error_cannot_pass_either_command(self):
        error = OSError(errno.EIO, "unreadable vault")
        for command in (check_wikilinks, privacy_scan):
            with self.subTest(command=command.__name__), patch.object(sys, "argv", ["check", str(self.root)]):
                out, err = StringIO(), StringIO()
                with patch("os.scandir", side_effect=error), redirect_stderr(err), redirect_stdout(out):
                    self.assertEqual(command.main(), 2)
                self.assertIn("unreadable vault", err.getvalue())
                self.assertEqual(out.getvalue(), "")

    def test_cli_leaves_no_local_bytecode(self):
        scripts = self.root / "scripts"
        shutil.copytree(SCRIPTS, scripts, ignore=shutil.ignore_patterns("__pycache__"))
        before = set(self.root.rglob("*"))
        for name in (LINKS, PRIVACY):
            result = subprocess.run([sys.executable, str(scripts / name), str(self.root)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(set(self.root.rglob("*")), before)

    def test_missing_root(self):
        for script in (LINKS, PRIVACY):
            result = run_check(script, self.root, "absent")
            self.assertEqual(result.returncode, 2)
            self.assertIn("root does not exist", result.stderr)

    def test_skip_directories_are_relative_to_selected_root(self):
        self.write("build/vault/note.md", "[[missing]] " + "pass" + "word: synthetic")
        for script in (LINKS, PRIVACY):
            self.assertEqual(run_check(script, self.root, "build/vault").returncode, 1)

    def test_file_is_not_a_vault(self):
        self.write("note.md", "")
        for script in (LINKS, PRIVACY):
            self.assertEqual(run_check(script, self.root, "note.md").returncode, 2)
