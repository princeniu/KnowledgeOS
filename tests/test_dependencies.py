"""Keep release commands independent and their runtime free of development dependencies."""
import ast
from graphlib import TopologicalSorter
from pathlib import Path
import unittest


class ScriptDependencies(unittest.TestCase):
    def test_runtime_import_direction(self):
        scripts = Path(__file__).resolve().parents[1] / "docs" / "scripts"
        modules = {p.stem: p for p in scripts.glob("*.py")}
        commands = {"check_wikilinks", "privacy_scan"}
        graph = TopologicalSorter()
        for module, path in modules.items():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            imports = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.update(alias.name for alias in node.names)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.add(node.module)
                    if not node.module or node.module == "docs.scripts":
                        imports.update(alias.name for alias in node.names)
            siblings = {name.removeprefix("docs.scripts.").split(".")[0] for name in imports} & modules.keys()
            self.assertFalse(commands & siblings, f"{module} imports another command")
            self.assertNotIn("yaml", {name.split(".")[0] for name in imports})
            graph.add(module, *siblings)
        tuple(graph.static_order())  # Raises CycleError for a circular import.
