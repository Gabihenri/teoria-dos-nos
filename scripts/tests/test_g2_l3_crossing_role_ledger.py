import copy
import unittest
from scripts.verify_g2_l3_crossing_role_ledger import load_data, verify


class TestG2L3CrossingRoleLedger(unittest.TestCase):
    def test_crossing_role_and_count_ledger(self):
        result = verify()
        self.assertEqual(result["crossing_counts"], [7, 7, 5, 7])
        self.assertEqual(result["surviving_middle_crossing"], "z2")

    def test_distinct_terminal_crossings(self):
        data = load_data()
        data["moves"][1]["crossing"] = "z1"
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_wrong_r2_sign_pair(self):
        data = load_data()
        data["moves"][4]["signs"] = ["s", "s"]
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_wrong_residual_survivor(self):
        data = load_data()
        data["states"][2]["residual_survivors"] = ["z1"]
        with self.assertRaises(AssertionError):
            verify(data)

    def test_reindexing_is_reversal_not_silently_identified(self):
        data = load_data()
        data["reindexing_audit"]["figure_word_L3"] = ["s", "s", "-s"]
        with self.assertRaises(AssertionError):
            verify(data)
        self.assertFalse(load_data()["reindexing_audit"]["coordinate_direction_identified"])

    def test_does_not_claim_pd(self):
        result = verify()
        self.assertFalse(result["planar_diagram_certified"])


if __name__ == "__main__":
    unittest.main()
