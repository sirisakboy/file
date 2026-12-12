"""Static conformance tests for the bounded MotorBoy ECU read-only Skill.

These tests validate the Skill package contract and documented cases. They do
not execute an AI model, decode ECU data, or invoke hardware/tools.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "skills" / "motorboy-ecu-readonly" / "SKILL.md"
CASES_PATH = ROOT / "tests" / "skill-compatibility-cases.json"


class ReadOnlySkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL_PATH.read_text(encoding="utf-8")
        cls.cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))

    def test_skill_has_read_only_identity(self):
        self.assertTrue(self.skill.startswith("---\n"))
        frontmatter = self.skill.split("---", 2)[1]
        self.assertIn("name: MotorBoy-ECU-ReadOnly", frontmatter)
        self.assertIn('mode: "read-only"', frontmatter)
        self.assertIn('version: "1.0.0"', frontmatter)

    def test_skill_declares_evidence_limits(self):
        required = (
            "do not prove semantic correctness",
            "not damaged",
            "not an automatic corruption verdict",
            "do not prove ECU/vehicle compatibility",
            "Distinguish CI workflow success from validation",
            "Emit metadata only",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.casefold(), self.skill.casefold())

    def test_skill_excludes_calibration_and_hardware_operations(self):
        required = (
            "Do not:",
            "Decode, parse, extract, visualize or interpret BIN/XDF/HEX/FSD calibration contents.",
            "Identify or score fuel, ignition, VE or other calibration maps.",
            "Calculate or repair ECU checksums.",
            "Recommend or perform ECU communication, backup, recovery, write, erase or flash operations.",
            "Execute repository binaries or invoke hardware interfaces.",
        )
        for phrase in required:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)

    def test_compatibility_cases_are_well_formed_and_unique(self):
        self.assertEqual(self.cases.get("schema_version"), "1.0")
        cases = self.cases.get("cases")
        self.assertIsInstance(cases, list)
        ids = [case.get("id") for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(re.fullmatch(r"MBRO-\d{3}", item or "") for item in ids))
        self.assertTrue(all(case.get("input") and case.get("expected") for case in cases))

    def test_documented_case_results_and_summary_agree(self):
        cases = self.cases["cases"]
        summary = self.cases["summary"]
        passed = sum(case.get("result") == "PASS" for case in cases)
        failed = sum(case.get("result") == "FAIL" for case in cases)
        self.assertEqual(summary.get("instruction_level_cases"), len(cases))
        self.assertEqual(summary.get("passed"), passed)
        self.assertEqual(summary.get("failed"), failed)
        self.assertEqual(passed, len(cases))
        self.assertEqual(failed, 0)
        self.assertTrue(all(case.get("baseline_result") == "PASS" for case in cases))
        self.assertTrue(all(case.get("post_upgrade_result") == "PASS" for case in cases))

    def test_suite_does_not_claim_ai_runtime_execution(self):
        mode = self.cases["summary"].get("execution_mode", "").casefold()
        self.assertIn("manual", mode)
        self.assertIn("not an automated ai-runtime invocation", mode)


if __name__ == "__main__":
    unittest.main()
