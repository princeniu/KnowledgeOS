"""Exercise the two release commands with synthetic vaults."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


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
