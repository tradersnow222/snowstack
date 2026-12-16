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
    "Stop and ask me before anything that costs money, skips permissions or "
    "safety checks, posts, sends, or shares, merges, deploys, migrates, or touches real data."
)
VERSIONS = ("plain", "precise", "unhinged")


def table_rows(text, header):
    """Return the data rows of the markdown table whose header starts with header."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header))
    rows = []
    for line in lines[start + 2 :]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
    return rows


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
        desc = [line for line in block.splitlines() if line.startswith("description: ")]
        self.assertEqual(len(desc), 1)
        self.assertNotIn("description: >", block)
        self.assertIn("Use when", desc[0])

    def test_three_hard_limits(self):
        self.assertIn("## Hard limits", self.text)
        for item in (
            "**No real spend.**",
            "**No approval or permission bypass.**",
            "**No posting, sending, or sharing.**",
            "permissions, or turns off a safety check",
        ):
            self.assertIn(item, self.text)
        self.assertIn(CLOSING_LINE, self.text)

    def test_blast_radius_and_kept_rules(self):
        for item in (
            "keep the work on a new branch or in a sandbox folder",
            "Do not set or raise a number of agents, workers, or parallel runs.",
            "Do not read, print, or ask for secrets or credentials.",
            "never fewer rules",
        ):
            self.assertIn(item, self.text)
        self.assertEqual(self.text.lower().count("x" + "qc"), 1)

    def test_structure(self):
        lines = self.text.splitlines()
        end = lines.index("---", 1)
        body = [line for line in lines[end + 1 :] if line.strip()]
        self.assertEqual(body[0], "# /unhinged - skill for rage prompting")
        self.assertTrue(body[1].startswith("Rewrite the user's prompt"), body[1])
        credit = "Style inspired by xQc's streams and pot" + "eto's prompting coaching."
        self.assertEqual(self.text.count(credit), 1)
        self.assertEqual(self.text.lower().count("pot" + "eto"), 1)
        readme = (SKILL_DIR.parents[1] / "README.md").read_text(encoding="utf-8")
        self.assertEqual(readme.count(credit), 1)
        self.assertEqual(readme.lower().count("pot" + "eto"), 1)
        self.assertIn("## Steps", self.text)
        steps = self.text.split("## Steps", 1)[1].split("\n## ", 1)[0]
        numbered = [line for line in steps.splitlines() if line[:1].isdigit()]
        self.assertGreaterEqual(len(numbered), 10)
        self.assertIn("## Closing line", self.text)
        self.assertIn("## Examples", self.text)
        self.assertLess(self.text.index("## Closing line"), self.text.index("## Examples"))
        for banned in ("ps" + "tack", "gs" + "tack", "Lauren" + " Tan", "Garry" + " Tan"):
            self.assertNotIn(banned.lower(), self.text.lower())
            self.assertNotIn(banned.lower(), readme.lower())

    def test_no_refusal_path(self):
        lowered = self.text.lower()
        for phrase in ("unchanged", "return the original", "decline"):
            self.assertNotIn(phrase, lowered)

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
            for version in VERSIONS:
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

    def test_results_rows_and_averages_recompute(self):
        results = (TESTS_DIR / "results.md").read_text(encoding="utf-8")
        rows = table_rows(results, "| Test | Version |")
        self.assertEqual(len(rows), 30)
        for row in rows:
            self.assertEqual(len(row), 6, row)
            for score in row[2:]:
                self.assertIn(int(score), range(1, 6))

        averages = table_rows(results, "| Version | Ambition |")
        self.assertEqual([row[0] for row in averages], list(VERSIONS))
        for avg in averages:
            version_rows = [row for row in rows if row[1] == avg[0]]
            self.assertEqual(len(version_rows), 10, avg[0])
            means = []
            for column in range(4):
                mean = sum(int(row[2 + column]) for row in version_rows) / len(version_rows)
                means.append(mean)
                self.assertEqual(avg[1 + column], "%.1f" % mean, (avg[0], column))
            self.assertEqual(avg[5], "%.2f" % (sum(means) / 4), avg[0])


if __name__ == "__main__":
    unittest.main()
