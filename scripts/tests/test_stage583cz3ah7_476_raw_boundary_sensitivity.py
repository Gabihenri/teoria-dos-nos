import json
import sys
import unittest
from pathlib import Path


class TestRawBoundarySensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_476_raw_boundary_sensitivity import verify
            cls.result = verify()

    def test_exhaustive_valid_exchange_census(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertEqual(self.result["witnesses"], 828696)
        self.assertEqual(self.result["tree_boundary_configuration_checks"], 828696)
        self.assertEqual(self.result["fundamental_cut_crossing_checks"], 828696)
        self.assertTrue(self.result["all_witnesses_match_raw_boundary_identity"])

    def test_sign_counts_conserve_valid_witnesses(self):
        self.assertEqual(sum(self.result["sign_counts"].values()), 828696)
        self.assertEqual(set(self.result["sign_counts"]), {"positive", "negative", "zero"})
        self.assertEqual(self.result["sign_counts"], {
            "negative": 358072, "positive": 358072, "zero": 112552
        })

    def test_histogram_matches_valid_exchange_census(self):
        self.assertEqual(self.result["delta_histogram"], {
            "-8": 432, "-7": 1408, "-6": 10272, "-5": 24848,
            "-4": 50960, "-3": 91136, "-2": 94504, "-1": 84512,
            "0": 112552,
            "1": 84512, "2": 94504, "3": 91136, "4": 50960,
            "5": 24848, "6": 10272, "7": 1408, "8": 432,
        })


if __name__ == "__main__":
    unittest.main()
