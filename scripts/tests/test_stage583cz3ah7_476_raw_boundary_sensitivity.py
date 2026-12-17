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

    def test_exhaustive_exchange_census(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertEqual(self.result["witnesses"], 1860912)
        self.assertEqual(self.result["tree_boundary_configuration_checks"], 1860912)
        self.assertTrue(self.result["all_witnesses_match_raw_boundary_identity"])

    def test_sign_counts_conserve_witnesses(self):
        self.assertEqual(sum(self.result["sign_counts"].values()), 1860912)
        self.assertEqual(set(self.result["sign_counts"]), {"positive", "negative", "zero"})

    def test_histogram_matches_ah472(self):
        self.assertEqual(self.result["delta_histogram"], {
            "-8": 432, "-7": 4320, "-6": 18160, "-5": 54896,
            "-4": 99896, "-3": 142800, "-2": 199960, "-1": 221136,
            "0": 262480, "1": 205280, "2": 257728, "3": 216000,
            "4": 108368, "5": 53056, "6": 13408, "7": 2560, "8": 432,
        })


if __name__ == "__main__":
    unittest.main()
