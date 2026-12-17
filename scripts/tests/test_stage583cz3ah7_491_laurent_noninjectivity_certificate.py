import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_491_laurent_noninjectivity_certificate import verify


class TestAH491LaurentNoninjectivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_observed_multivalued_fiber(self):
        self.assertEqual(self.result["witness_class"], [1, 0, 1, 4])
        self.assertEqual(self.result["witness_pairs"], [[2, 2], [3, 3]])

    def test_distinct_polynomial_same_projection(self):
        self.assertTrue(self.result["noninjectivity_certified"])
        self.assertTrue(self.result["perturbation_preserves_nonnegative_integer_coefficients"])

    def test_full_census(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["multivalued_fibers"], 88)
        self.assertEqual(self.result["maximum_pairs_per_fiber"], 5)


if __name__ == "__main__":
    unittest.main()
