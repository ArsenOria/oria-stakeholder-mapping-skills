"""Verify the documented outputs and placement rules on Python 3.9."""

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MAP = SKILLS / "stakeholder-power-interest-map/scripts/map_stakeholders.py"
BRIEF = SKILLS / "stakeholder-engagement-brief/scripts/build_brief.py"
EXAMPLES = ROOT / "examples"
EXAMPLE = EXAMPLES / "maintenance-portal.json"


class StakeholderTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def run_script(self, script, path=EXAMPLE):
        return subprocess.run([sys.executable, "-B", str(script), str(path)], cwd=ROOT, capture_output=True)

    def run_json(self, script, data=None, *, raw=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_bytes(raw if raw is not None else json.dumps(self.data if data is None else data).encode())
            return self.run_script(script, path)

    def assert_rejected(self, phrase, data=None, *, raw=None):
        for script in (MAP, BRIEF):
            with self.subTest(script=script.name):
                result = self.run_json(script, data, raw=raw)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(phrase.encode(), result.stderr)

    def test_map_matches_example(self):
        result = self.run_script(MAP)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, (EXAMPLES / "portal-map.md").read_bytes())

    def test_brief_matches_example(self):
        result = self.run_script(BRIEF)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, (EXAMPLES / "portal-brief.md").read_bytes())

    def test_all_four_quadrants_and_unplaced(self):
        output = self.run_script(MAP).stdout.decode()
        for fragment in (
            "Operations lead | High | High | Manage closely",
            "Budget committee | High | Low | Keep satisfied",
            "Frontline teams | Low | High | Consult with",
            "Regional observers | Low | Low | Keep informed",
            "Vendor support | Unknown | High | Unplaced",
        ):
            self.assertIn(fragment, output)

    def test_brief_preserves_uncertainty_and_evidence(self):
        output = self.run_script(BRIEF).stdout.decode()
        self.assertIn("Confirm power before selecting a contact level.", output)
        self.assertIn("source `PILOT-05`", output)
        self.assertIn("Approval rights still need confirmation", output)
        self.assertNotIn("Vendor support | Manage closely", output)

    def test_both_missing_and_partial_source(self):
        self.data["stakeholders"] = self.data["stakeholders"][:2]
        self.data["stakeholders"][0]["power"] = None
        self.data["stakeholders"][0]["interest"] = None
        self.data["stakeholders"][1]["power"].pop("source")
        map_output = self.run_json(MAP).stdout.decode()
        brief_output = self.run_json(BRIEF).stdout.decode()
        self.assertIn("0 mapped · 2 unplaced", map_output)
        self.assertIn("power: level unknown, interest: level unknown", map_output)
        self.assertIn("High (unconfirmed) | Low | Unplaced | power: missing source", map_output)
        self.assertIn("Confirm power and interest before selecting a contact level.", brief_output)

    def test_source_without_rationale_never_places(self):
        self.data["stakeholders"] = self.data["stakeholders"][:1]
        self.data["stakeholders"][0]["interest"].pop("rationale")
        self.assertIn(b"Unplaced | interest: missing rationale", self.run_json(MAP).stdout)

    def test_literal_names_and_rationale(self):
        row = self.data["stakeholders"][0]
        row["role"] = "Design | Tools *Group*"
        row["power"]["rationale"] = "Review <portal> #1 & approval"
        for script in (MAP, BRIEF):
            output = self.run_json(script).stdout.decode()
            self.assertIn(r"Design \| Tools \*Group\*", output)
            self.assertIn(r"Review &lt;portal&gt; \#1 &amp; approval", output)

    def test_duplicate_role_id(self):
        self.data["stakeholders"].append(copy.deepcopy(self.data["stakeholders"][0]))
        self.assert_rejected("repeats a stakeholder ID")

    def test_invalid_calendar_date(self):
        self.data["as_of"] = "2026-02-29"
        self.assert_rejected("valid YYYY-MM-DD date")

    def test_empty_rows(self):
        self.data["stakeholders"] = []
        self.assert_rejected("nonempty array")

    def test_missing_axis_key(self):
        self.data["stakeholders"][0].pop("power")
        self.assert_rejected("missing: power")

    def test_wrong_axis_level(self):
        self.data["stakeholders"][0]["power"]["level"] = "medium"
        self.assert_rejected("level must be high, low or unknown")

    def test_invalid_source_identifier(self):
        self.data["stakeholders"][0]["power"]["source"] = "abc`def"
        self.assert_rejected("ASCII letters")

    def test_invalid_utf8_and_duplicate_json_key(self):
        self.assert_rejected("readable UTF-8", raw=b"\xff")
        self.assert_rejected("duplicate JSON key", raw=b'{"decision":"one","decision":"two"}')

    def test_portable_helpers_are_identical(self):
        self.assertEqual((MAP.parent / "stakeholders.py").read_bytes(), (BRIEF.parent / "stakeholders.py").read_bytes())


if __name__ == "__main__":
    unittest.main()
