#!/usr/bin/env python3
"""Regression tests for verify_g2_L3_transcription_readiness.py."""
import copy
import json
import unittest
from pathlib import Path

from verify_g2_L3_transcription_readiness import validate

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "data" / "g2_L3_tangle_transcription.template.json"


class G2L3ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    def test_reference_template_passes_bookkeeping(self):
        self.assertEqual(validate(copy.deepcopy(self.base)), [])

    def test_reference_template_fails_geometric_readiness(self):
        errors = validate(copy.deepcopy(self.base), require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_wrong_final_sign_multiplicity_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["stages"][3]["twist_word"] = ["-s", "-s", "s"]
        self.assertTrue(any("exactly one opposite sign" in e for e in validate(data)))

    def test_wrong_intermediate_length_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["stages"][2]["twist_word"] = ["s", "s"]
        self.assertTrue(any("expected twist word length 1" in e for e in validate(data)))

    def test_reordered_move_ledger_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["move_certificates"][0], data["move_certificates"][1] = (
            data["move_certificates"][1], data["move_certificates"][0]
        )
        self.assertTrue(any("move ledger" in e for e in validate(data)))

    def test_non_object_root_returns_validation_error(self):
        self.assertIn("document root must be a JSON object", validate([]))

    def test_non_object_stage_returns_validation_error(self):
        data = copy.deepcopy(self.base)
        data["stages"][1] = None
        self.assertIn("every stage must be a JSON object", validate(data))

    def test_non_list_move_ledger_returns_validation_error(self):
        data = copy.deepcopy(self.base)
        data["move_certificates"] = None
        errors = validate(data)
        self.assertIn("move_certificates must be a list", errors)
        self.assertTrue(any("move ledger" in error for error in errors))

    def test_non_list_crossings_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["stages"][0]["crossings"] = {}
        self.assertIn("S0: crossings must be a list", validate(data))

    def test_non_object_crossing_does_not_crash_completeness_check(self):
        data = copy.deepcopy(self.base)
        data["stages"][0]["crossings"] = [None]
        self.assertTrue(any("geometric certificate incomplete" in error
                            for error in validate(data, require_complete=True)))

    def test_duplicate_stage_id_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["stages"][1]["id"] = "S0"
        self.assertTrue(any("stage IDs must be unique" in e for e in validate(data)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
