import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_489_bivariate_boundary_generating_function import verify


class TestAH489BivariateBoundaryGeneratingFunction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_full_census(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)

    def test_transposition(self):
        self.assertTrue(self.result["all_bivariate_histograms_transpose_exactly"])
        self.assertTrue(self.result["all_reverse_class_sizes_equal"])
        self.assertEqual(self.result["generating_identity"],
                         "F_reverse(z,w)=F_forward(w,z)")

    def test_four_fixed_and_four_paired_directions(self):
        self.assertEqual(self.result["self_reversing_classes_checked"], 4)
        self.assertEqual(self.result["paired_class_directions_checked"], 4)


if __name__ == "__main__":
    unittest.main()
