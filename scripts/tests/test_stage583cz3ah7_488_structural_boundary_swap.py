import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_488_structural_boundary_swap import verify


class TestAH488StructuralBoundarySwap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_valid_exchanges(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertTrue(self.result["structural_boundary_swap_verified"])

    def test_reverse_components_and_boundary_counts(self):
        self.assertTrue(self.result["reverse_component_partition_preserved"])
        self.assertEqual(
            self.result["identity"],
            "X_reverse=Y_forward and Y_reverse=X_forward"
        )

    def test_all_exponent_pairs_follow_structurally(self):
        self.assertIn("every pair of nonnegative integer exponents",
                      self.result["all_degrees_consequence"])


if __name__ == "__main__":
    unittest.main()
