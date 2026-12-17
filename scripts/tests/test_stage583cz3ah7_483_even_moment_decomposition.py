import json
import sys
import unittest
from pathlib import Path


class TestAH483EvenMomentDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from scripts.verify_stage583cz3ah7_483_even_moment_decomposition import verify
        cls.result = verify()

    def test_global_moments_reproduced(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["global_even_moments"], {
            "2": 6371488, "4": 112033888,
            "6": 2855399008, "8": 92571596128,
        })
        self.assertTrue(self.result["classwise_moments_sum_to_global"])

    def test_all_eight_classes_contribute(self):
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(len(self.result["class_even_moment_contributions"]), 8)

    def test_reversal_pairs_preserve_even_moments(self):
        self.assertEqual(len(self.result["reverse_pairs_even_moment_audit"]), 2)
        self.assertTrue(self.result["all_reverse_pairs_have_equal_even_moments"])
        for pair in self.result["reverse_pairs_even_moment_audit"]:
            self.assertEqual(pair["moments_each"]["2"] * 2,
                             pair["pair_moment_sums"]["2"])
            self.assertEqual(pair["moments_each"]["8"] * 2,
                             pair["pair_moment_sums"]["8"])


if __name__ == "__main__":
    unittest.main()
