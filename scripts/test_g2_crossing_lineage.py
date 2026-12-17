#!/usr/bin/env python3
"""Tests for the G2 crossing-lineage bookkeeping verifier."""
import copy
import unittest

from verify_g2_crossing_lineage import validate


def crossing(cid):
    return {"id": cid}


def fixture():
    return {
        "stages": [
            {"id": "S0", "crossings": [crossing(x) for x in ("L", "C", "R")]},
            {"id": "S1", "crossings": [crossing(x) for x in ("L", "C", "R")]},
            {"id": "S2", "crossings": [crossing("C")]},
            {"id": "S3", "crossings": [crossing(x) for x in ("C", "N1", "N2")]},
        ],
        "crossing_lineage": [
            {"move_id": "M1", "type": "R3", "from": "S0", "to": "S1",
             "persistent": ["L", "C", "R"], "removed": [], "introduced": []},
            {"move_id": "M2", "type": "R1", "from": "S1", "to": "S2",
             "persistent": ["C"], "removed": ["L", "R"], "introduced": []},
            {"move_id": "M3", "type": "R2", "from": "S2", "to": "S3",
             "persistent": ["C"], "removed": [], "introduced": ["N1", "N2"]},
        ],
    }


class CrossingLineageTests(unittest.TestCase):
    def test_consistent_lineage_passes(self):
        self.assertEqual(validate(fixture()), [])

    def test_r3_cannot_create_or_remove_crossings(self):
        data = fixture()
        data["crossing_lineage"][0]["introduced"] = ["new"]
        self.assertTrue(any("R3 must preserve" in e for e in validate(data)))

    def test_r1_removal_count_is_checked(self):
        data = fixture()
        data["crossing_lineage"][1]["removed"] = ["L"]
        self.assertTrue(any("expected 2 removed" in e for e in validate(data)))

    def test_r2_pair_creation_is_checked(self):
        data = fixture()
        data["crossing_lineage"][2]["introduced"] = ["N1"]
        self.assertTrue(any("expected 2 introduced" in e for e in validate(data)))

    def test_source_partition_must_be_exact(self):
        data = fixture()
        data["crossing_lineage"][1]["persistent"] = ["C", "ghost"]
        self.assertTrue(any("must equal source" in e for e in validate(data)))

    def test_lineage_categories_must_be_disjoint(self):
        data = fixture()
        data["crossing_lineage"][0]["removed"] = ["L"]
        self.assertTrue(any("pairwise disjoint" in e for e in validate(data)))

    def test_stage_local_duplicate_is_rejected(self):
        data = fixture()
        data["stages"][0]["crossings"].append(crossing("L"))
        self.assertTrue(any("unique within the stage" in e for e in validate(data)))

    def test_malformed_transition_does_not_crash(self):
        data = fixture()
        data["crossing_lineage"][0] = None
        self.assertTrue(any("transition must be an object" in e for e in validate(data)))

    def test_unhashable_stage_id_returns_error(self):
        data = fixture()
        data["stages"][0]["id"] = ["S0"]
        self.assertTrue(any("non-empty string ID" in e for e in validate(data)))

    def test_empty_diagrams_are_rejected(self):
        data = fixture()
        for stage in data["stages"]:
            stage["crossings"] = []
        self.assertTrue(any("expected" in e and "crossings" in e for e in validate(data)))

    def test_unexpected_extra_stage_is_rejected(self):
        data = fixture()
        data["stages"].append({"id": "S4", "crossings": []})
        self.assertTrue(any("exactly S0" in e for e in validate(data)))

    def test_removed_crossing_identity_cannot_be_reused_by_r2(self):
        data = fixture()
        data["stages"][3]["crossings"] = [crossing("C"), crossing("L"), crossing("N2")]
        data["crossing_lineage"][2]["introduced"] = ["L", "N2"]
        self.assertTrue(any("introduced IDs must be new" in e for e in validate(data)))




if __name__ == "__main__":
    unittest.main(verbosity=2)
