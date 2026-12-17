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

    def test_boolean_move_multiplicity_is_not_accepted_as_integer_one(self):
        data = self._complete_fixture()
        data["move_certificates"][2]["multiplicity"] = True
        errors = validate(data, require_complete=True)
        self.assertIn(
            "move multiplicities must be integers; booleans are not accepted",
            errors,
        )

    def test_non_string_move_identifier_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["move_certificates"][0]["id"] = ["M1"]
        errors = validate(data)
        self.assertIn(
            "move id, type, from, and to fields must be non-empty strings",
            errors,
        )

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

    def _complete_fixture(self):
        data = copy.deepcopy(self.base)
        for index, stage in enumerate(data["stages"]):
            edges = [f"s{index}-{edge}" for edge in ("a", "b", "c", "d")]
            stage["crossings"] = [{
                "id": f"c{index}",
                "sign": "+",
                "cyclic_half_edges": edges,
                "over_strand": f"s{index}-a-s{index}-c",
                "oriented_half_edges": list(edges),
                "local_disk": f"D{index}",
            }]
        for move in data["move_certificates"]:
            move["verified"] = True
            move["support_disks"] = [f'{move["id"]}-disk-{i}' for i in range(move["multiplicity"])]
        return data

    def test_crossing_identifier_must_be_nonblank_string(self):
        for invalid in (" ", ["crossing"], 7):
            with self.subTest(invalid=invalid):
                data = self._complete_fixture()
                data["stages"][0]["crossings"][0]["id"] = invalid
                errors = validate(data, require_complete=True)
                self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_over_strand_must_be_nonblank_string(self):
        for invalid in (" ", ["strand"], 7):
            with self.subTest(invalid=invalid):
                data = self._complete_fixture()
                data["stages"][0]["crossings"][0]["over_strand"] = invalid
                errors = validate(data, require_complete=True)
                self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_local_disk_must_be_nonblank_string(self):
        for invalid in (" ", ["disk"], 7):
            with self.subTest(invalid=invalid):
                data = self._complete_fixture()
                data["stages"][0]["crossings"][0]["local_disk"] = invalid
                errors = validate(data, require_complete=True)
                self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_duplicate_crossing_ids_within_stage_rejected(self):
        data = self._complete_fixture()
        data["stages"][0]["crossings"].append(copy.deepcopy(data["stages"][0]["crossings"][0]))
        errors = validate(data, require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_unhashable_crossing_id_is_rejected_without_crashing(self):
        data = self._complete_fixture()
        data["stages"][0]["crossings"][0]["id"] = ["crossing-A"]
        errors = validate(data, require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_persistent_crossing_and_half_edge_ids_across_stages_allowed(self):
        data = self._complete_fixture()
        for stage in data["stages"][1:]:
            stage["crossings"] = copy.deepcopy(data["stages"][0]["crossings"])
        errors = validate(data, require_complete=True)
        self.assertFalse(any("geometric certificate incomplete" in e for e in errors))

    def test_repeated_half_edge_rejected_in_complete_mode(self):
        data = self._complete_fixture()
        data["stages"][0]["crossings"][0]["cyclic_half_edges"] = ["a", "a", "c", "d"]
        data["stages"][0]["crossings"][0]["oriented_half_edges"] = ["a", "a", "c", "d"]
        errors = validate(data, require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_malformed_nested_half_edge_does_not_crash(self):
        data = self._complete_fixture()
        data["stages"][0]["crossings"][0]["cyclic_half_edges"] = [["nested"], "b", "c", "d"]
        errors = validate(data, require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_empty_support_disk_identifier_rejected(self):
        data = self._complete_fixture()
        data["move_certificates"][0]["support_disks"] = ["" , ""]
        errors = validate(data, require_complete=True)
        self.assertTrue(any("geometric certificate incomplete" in e for e in errors))

    def test_duplicate_stage_id_is_rejected(self):
        data = copy.deepcopy(self.base)
        data["stages"][1]["id"] = "S0"
        self.assertTrue(any("stage IDs must be unique" in e for e in validate(data)))

    def test_unhashable_stage_id_is_rejected_without_crashing(self):
        data = copy.deepcopy(self.base)
        data["stages"][1]["id"] = ["S1"]
        self.assertIn(
            "every stage needs a non-empty string ID",
            validate(data),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
