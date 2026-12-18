import json
import unittest
from pathlib import Path
from scripts.verify_g2_l3_visual_ledger import load_ledger, verify

class TestG2L3VisualLedger(unittest.TestCase):
    def test_source_grounded_counts_and_moves(self):
        result = verify()
        self.assertEqual(result["crossing_counts"], [7, 7, 5, 7])
        self.assertEqual(result["move_sequence"], ["2xR3", "2xR1", "R2"])

    def test_does_not_claim_independent_pd(self):
        result = verify()
        self.assertFalse(result["independent_PD"])
        self.assertFalse(result["geometric_isotopy_certified"])

    def test_rejects_invented_pd_status(self):
        data = load_ledger()
        data["conventions"]["pd_code_assigned"] = True
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_bad_crossing_total(self):
        data = load_ledger()
        data["states"][2]["total_crossings"] = 6
        with self.assertRaises(AssertionError):
            verify(data)

    def test_rejects_bad_transition(self):
        data = load_ledger()
        data["transitions"][1]["crossing_count_change"] = 0
        with self.assertRaises(AssertionError):
            verify(data)

if __name__ == "__main__":
    unittest.main()
