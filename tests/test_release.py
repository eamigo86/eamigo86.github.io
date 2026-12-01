"""Tests for release.py and the workflow trigger rules. Standard library only, no network."""
import re
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import release  # noqa: E402

TODAY = date(2026, 11, 30)


class NextTag(unittest.TestCase):
    def test_no_tags(self):
        self.assertEqual(release.next_tag([], TODAY), "v2026.11.01")

    def test_same_month_increments(self):
        self.assertEqual(release.next_tag(["v2026.11.01", "v2026.11.02"], TODAY), "v2026.11.03")

    def test_new_month_restarts(self):
        self.assertEqual(release.next_tag(["v2026.10.07", "v2025.11.04"], TODAY), "v2026.11.01")

    def test_ignores_non_matching(self):
        tags = ["v1.2.3", "v2026.11.5", "v2026.11.003", "x2026.11.09", "v2026.11.02-rc1"]
        self.assertEqual(release.next_tag(tags, TODAY), "v2026.11.01")

    def test_numeric_comparison(self):
        self.assertEqual(release.next_tag(["v2026.11.09", "v2026.11.10"], TODAY), "v2026.11.11")
        self.assertEqual(release.next_tag(["v2026.11.09"], TODAY), "v2026.11.10")


class WorkflowGuards(unittest.TestCase):
    def read(self, name):
        return (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")

    def test_deploy_runs_on_tags_only(self):
        text = self.read("deploy.yml")
        self.assertRegex(text, r"tags:\s*[\[-]?\s*[\"']?v\[0-9\]\+")
        self.assertNotIn("branches:", text)

    def test_deploy_stamps_the_release_tag(self):
        text = self.read("deploy.yml")
        self.assertIn("git describe --tags --exact-match", text)
        self.assertIn('--rev "$rev"', text)

    def test_ci_never_publishes(self):
        text = self.read("ci.yml")
        self.assertNotIn("deploy-pages", text)
        self.assertNotIn("upload-pages-artifact", text)


class MakefileHelp(unittest.TestCase):
    def test_help_lists_every_target_with_a_description(self):
        targets = re.findall(r"^([a-z][a-z-]*):", (ROOT / "Makefile").read_text(encoding="utf-8"), re.M)
        self.assertIn("help", targets)
        listing = subprocess.run(["make", "-s", "help"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        for target in targets:
            self.assertRegex(listing, rf"(?m)^\s*{re.escape(target)}\s+\S", f"'{target}' is missing from make help")


if __name__ == "__main__":
    unittest.main()
