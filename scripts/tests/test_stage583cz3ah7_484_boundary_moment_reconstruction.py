import sys
import unittest
from pathlib import Path


class TestAH484BoundaryMomentReconstruction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from scripts.verify_stage583cz3ah7_484_boundary_moment_reconstruction import verify
        cls.result = verify()

    def test_global_moments_reconstructed(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["global_even_moments_reconstructed"], {
            "2": 6371488, "4": 112033888,
            "6": 2855399008, "8": 92571596128,
        })
        self.assertEqual(self.result["global_even_moments_direct"],
                         self.result["global_even_moments_reconstructed"])

    def test_classwise_binomial_identity(self):
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertTrue(self.result["all_class_binomial_identities_verified"])
        self.assertTrue(self.result["all_class_sums_reproduce_global_moments"])

    def test_mixed_boundary_moments_are_recorded(self):
        for row in self.result["class_results"].values():
            self.assertGreater(row["count"], 0)
            self.assertIn("8,0", row["mixed_raw_boundary_moments"])
            self.assertIn("0,8", row["mixed_raw_boundary_moments"])


if __name__ == "__main__":
    unittest.main()
