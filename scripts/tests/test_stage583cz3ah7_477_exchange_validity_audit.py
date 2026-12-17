import json
import sys
import unittest
from pathlib import Path


class TestExchangeValidityAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_477_exchange_validity_audit import verify
            cls.result = verify()

    def test_all_candidates_are_classified(self):
        self.assertEqual(self.result["candidate_configurations"], 1860912)
        self.assertEqual(self.result["valid_tree_exchanges"], 828696)
        self.assertEqual(self.result["invalid_disconnected_candidates"], 1032216)
        self.assertTrue(self.result["all_candidates_classified"])

    def test_connectivity_is_equivalent_to_fundamental_cut_crossing(self):
        self.assertTrue(self.result["connectivity_iff_inserted_edge_crosses_cut_of_T_minus_f"])

    def test_valid_histogram_matches_corrected_ah476(self):
        self.assertEqual(sum(self.result["valid_delta_histogram"].values()), 828696)
        self.assertEqual(self.result["valid_delta_histogram"], {
            "-8": 432, "-7": 1408, "-6": 10272, "-5": 24848,
            "-4": 50960, "-3": 91136, "-2": 94504, "-1": 84512,
            "0": 112552,
            "1": 84512, "2": 94504, "3": 91136, "4": 50960,
            "5": 24848, "6": 10272, "7": 1408, "8": 432,
        })


if __name__ == "__main__":
    unittest.main()
