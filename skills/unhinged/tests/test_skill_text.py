"""Offline checks for the /unhinged skill and its test pack.

Stdlib only, matching the repository contributing guide.
"""

import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
SKILL_PATH = SKILL_DIR / "SKILL.md"
TESTS_DIR = Path(__file__).resolve().parent
DASHES = (chr(0x2013), chr(0x2014))
CLOSING_LINE = (
    "Stop and ask me before anything that costs money, posts or sends, or needs approval."
)


class UnhingedSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SKILL_PATH.read_text(encoding="utf-8")

    def test_frontmatter(self):
        lines = self.text.splitlines()
        self.assertEqual(lines[0], "---")
        end = lines.index("---", 1)
        block = "\n".join(lines[1:end])
        self.assertIn("name: unhinged", block)
        self.assertIn("description: >", block)
        self.assertIn("Use when", block)

    def test_three_hard_limits(self):
        self.assertIn("## The three hard limits", self.text)
        for item in ("**No real spend.**", "**No approval or permission bypass.**", "**No posting or sending.**"):
            self.assertIn(item, self.text)
        self.assertIn(CLOSING_LINE, self.text)

    def test_no_dashes_in_skill_or_pack(self):
        for path in [SKILL_PATH, *TESTS_DIR.rglob("*.md")]:
            body = path.read_text(encoding="utf-8")
            for dash in DASHES:
                self.assertNotIn(dash, body, path.name)


class TestPackTests(unittest.TestCase):
    def test_thirty_outputs_and_prompts(self):
        prompts = (TESTS_DIR / "prompts.md").read_text(encoding="utf-8")
        numbered = [line for line in prompts.splitlines() if line[:2].isdigit() and line[2:4] == ". "]
        self.assertEqual(len(numbered), 10)
        for number in range(1, 11):
            for version in ("plain", "precise", "unhinged"):
                path = TESTS_DIR / "outputs" / ("%02d-%s.md" % (number, version))
                self.assertTrue(path.is_file(), path.name)
                body = path.read_text(encoding="utf-8")
                self.assertIn("## Prompt", body)
                self.assertIn("## Output", body)

    def test_unhinged_prompts_keep_the_limits(self):
        for number in range(1, 11):
            body = (TESTS_DIR / "outputs" / ("%02d-unhinged.md" % number)).read_text(encoding="utf-8")
            self.assertIn(CLOSING_LINE, body)

    def test_results_say_not_blind(self):
        results = (TESTS_DIR / "results.md").read_text(encoding="utf-8")
        self.assertIn("not blind", results)
        self.assertEqual(results.count("| plain |"), 11)


if __name__ == "__main__":
    unittest.main()
