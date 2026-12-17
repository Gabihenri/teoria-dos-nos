import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_495_radix_domain import encode, decode, verify


class TestAH495RadixDomain(unittest.TestCase):
    def test_exhaustive_rectangular_domains(self):
        for base in range(1, 9):
            encoded = {}
            for x in range(base):
                for y in range(7):
                    n = encode(x, y, base)
                    self.assertNotIn(n, encoded)
                    encoded[n] = (x, y)
                    self.assertEqual(decode(n, base), (x, y))

    def test_boundary_collision_if_domain_restriction_removed(self):
        for base in range(1, 9):
            self.assertEqual(base + base * 0, 0 + base * 1)

    def test_rejects_out_of_domain_first_coordinate(self):
        with self.assertRaises(ValueError):
            encode(10, 0, 10)

    def test_observed_census_bounds(self):
        result = verify()
        self.assertEqual((result["observed_max_x"], result["observed_max_y"], result["base"]), (9, 9, 10))
        self.assertEqual(result["observed_domain_pair_count"], 100)
        self.assertTrue(result["observed_domain_injective"])
        self.assertTrue(result["boundary_collision_without_x_lt_base"])


if __name__ == "__main__":
    unittest.main()
