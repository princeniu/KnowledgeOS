"""Check the shipped Markdown against the editable schema pack."""
from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


class SchemaPack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = yaml.safe_load((ROOT / "config/taxonomy.yaml").read_text(encoding="utf-8"))

    def test_published_schema_vocabulary(self):
        # Users can extend the starter. Existing capture prompts still use these identifiers.
        self.assertLessEqual(
            {"project", "workflow", "idea", "learning_note", "research_concept",
             "research_entity", "comparison", "query_synthesis", "review"},
            {page["name"] for page in self.schema["page_types"]},
        )
        evidence = self.schema["retrieval_evidence"]
        self.assertLessEqual({"exact_title_match", "alias_hit", "keyword_exact", "high_semantic_match",
                              "weak_semantic", "no_match"}, evidence["labels"].keys())
        self.assertLessEqual({"exists", "probable", "unknown"}, evidence["create_safety"].keys())

    def test_routes_and_index(self):
        index = (ROOT / "INDEX.md").read_text(encoding="utf-8")
        for group in ("taxonomy", "optional_domains"):
            for key, route in self.schema[group].items():
                with self.subTest(group=group, key=key):
                    directory = (ROOT / route).resolve()
                    self.assertTrue(directory.is_relative_to(ROOT))
                    self.assertTrue((directory / "README.md").is_file(), route)
                    self.assertIn(f"[[{route}/README]]", index)

    def test_pack_entry_points_resolve_to_the_consent_rule(self):
        protocol = (ROOT / "CAPTURE_PROTOCOL.md").read_text(encoding="utf-8")
        self.assertIn("### Optional domains", protocol.splitlines())
        for route in self.schema["optional_domains"].values():
            with self.subTest(route=route):
                readme = (ROOT / route / "README.md").read_text(encoding="utf-8")
                if "(agent-routing-rules.md)" in readme:
                    rules = (ROOT / route / "agent-routing-rules.md").read_text(encoding="utf-8")
                    self.assertIn("[[CAPTURE_PROTOCOL#Optional domains]]", rules)

    def test_period_indexes_follow_the_configured_route(self):
        for index, cadence in (("DAILY_LOG.md", "daily"), ("WEEKLY_REVIEW.md", "weekly")):
            text = (ROOT / index).read_text(encoding="utf-8")
            template = re.search(r"```text\n([^\n]+)\n```", text)
            self.assertIsNotNone(template)
            self.assertTrue(template.group(1).startswith(f"<reviews>/{cadence}/"))
            self.assertIn("taxonomy.reviews", text)

    def test_page_type_templates(self):
        types = self.schema["page_types"]
        self.assertEqual(len(types), len({page["name"] for page in types}))
        for page in types:
            with self.subTest(page=page["name"]):
                self.assertTrue(page["quality_bar"])
                self.assertTrue(page["required_sections"])
                self.assertTrue(page["update_policy"]["create_when"])
                area = ROOT / self.schema["taxonomy"][page["path_key"]]
                directory = (area / page.get("path_suffix", "")).resolve()
                self.assertTrue(directory.is_relative_to(area.resolve()))
                self.assertTrue(directory.is_dir())
                template = directory / "template.md"
                if not template.exists():
                    template = area / "template.md"
                self.check_sections(page, template)

    def check_sections(self, page, path):
        headings = re.findall(r"^## (.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
        for heading in page["required_sections"]:
            self.assertIn(heading, headings, f"{path.relative_to(ROOT)} lacks {heading}")

    def test_examples_use_their_routed_type(self):
        types = {page["name"]: page for page in self.schema["page_types"]}
        for key in {page["path_key"] for page in types.values()}:
            example = ROOT / self.schema["taxonomy"][key] / "example.md"
            with self.subTest(example=example):
                text = example.read_text(encoding="utf-8")
                header = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
                self.assertIsNotNone(header, "Declare the example's schema type in frontmatter")
                page = types[yaml.safe_load(header.group(1))["type"]]
                self.assertEqual(page["path_key"], key)
                self.check_sections(page, example)
