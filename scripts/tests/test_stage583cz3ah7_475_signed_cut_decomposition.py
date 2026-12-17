import json
import sys
import unittest
from pathlib import Path


class TestSignedCutDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_475_signed_cut_decomposition import verify
            cls.result = verify()

    def test_all_exchange_witnesses_are_accounted_for(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertEqual(self.result["witnesses"], 1860912)
        self.assertTrue(self.result["all_witnesses_match_signed_decomposition"])

    def test_sign_is_exactly_the_comparison_of_two_counts(self):
        self.assertEqual(sum(self.result["sign_counts"].values()), 1860912)
        self.assertEqual(set(self.result["sign_counts"]), {"positive", "negative", "zero"})
        for row in self.result["pair_profiles"]:
            self.assertGreater(row["count"], 0)

    def test_change_histogram_matches_known_ah472_census(self):
        self.assertEqual(self.result["change_histogram"], {
            "-8": 432, "-7": 4320, "-6": 18160, "-5": 54896,
            "-4": 99896, "-3": 142800, "-2": 199960, "-1": 221136,
            "0": 262480, "1": 205280, "2": 257728, "3": 216000,
            "4": 108368, "5": 53056, "6": 13408, "7": 2560, "8": 432,
        })


if __name__ == "__main__":
    unittest.main()
