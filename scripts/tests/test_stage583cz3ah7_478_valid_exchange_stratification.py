import json
import sys
import unittest
from pathlib import Path


class TestValidExchangeStratification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_478_valid_exchange_stratification import verify
            cls.result = verify()

    def test_only_valid_tree_exchanges_are_counted(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertEqual(self.result["valid_tree_exchange_witnesses"], 828696)
        self.assertTrue(self.result["all_profiles_restrict_to_valid_tree_exchanges"])
        self.assertTrue(self.result["all_valid_exchange_deltas_match_raw_boundary_identity"])

    def test_role_profiles_conserve_all_valid_witnesses(self):
        for key in ("retained_edge_profiles", "removed_edge_profiles", "inserted_edge_profiles"):
            self.assertEqual(sum(row["count"] for row in self.result[key]), 828696)
            self.assertEqual(len(self.result[key]), 18)

    def test_incidence_profiles_conserve_all_valid_witnesses(self):
        self.assertGreaterEqual(self.result["endpoint_incidence_pattern_count"], 1)
        self.assertLessEqual(self.result["endpoint_incidence_pattern_count"], 9)
        self.assertEqual(
            sum(row["count"] for row in self.result["endpoint_incidence_profiles"]),
            828696,
        )

    def test_global_histogram_matches_ah476(self):
        self.assertEqual(self.result["global_delta_histogram"], {
            "-8": 432, "-7": 1408, "-6": 10272, "-5": 24848,
            "-4": 50960, "-3": 91136, "-2": 94504, "-1": 84512,
            "0": 112552,
            "1": 84512, "2": 94504, "3": 91136, "4": 50960,
            "5": 24848, "6": 10272, "7": 1408, "8": 432,
        })


if __name__ == "__main__":
    unittest.main()
