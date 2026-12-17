import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_497_fixed_width_bound import mixed_code, minimum_bits, verify


class TestAH497FixedWidthBound(unittest.TestCase):
    def test_power_of_two_cardinality(self):
        self.assertEqual(minimum_bits(8), 3)

    def test_non_power_of_two_cardinality(self):
        self.assertEqual(minimum_bits(9), 4)

    def test_singleton_domain(self):
        self.assertEqual(minimum_bits(1), 0)

    def test_mixed_codes_cover_box(self):
        bounds = (2, 1, 3)
        codes = {mixed_code(v, bounds) for v in __import__("itertools").product(range(3), range(2), range(4))}
        self.assertEqual(codes, set(range(24)))

    def test_invalid_vector_rejected(self):
        with self.assertRaises(ValueError):
            mixed_code((3, 0), (2, 1))

    def test_full_verifier(self):
        result = verify()
        self.assertTrue(result["all_images_contiguous"])
        self.assertTrue(result["fixed_width_lower_bound_attained"])


if __name__ == "__main__":
    unittest.main()
