import unittest
from scripts.verify_r3_geometric_model import (
    crossing_positions, endpoint_coordinates, validate_family_parameter,
)

class GeometricR3FamilyTests(unittest.TestCase):
    def test_positive_parameter_order(self):
        self.assertEqual(validate_family_parameter(0.2), [])
        p = crossing_positions(0.2)
        self.assertLess(p["AB"], p["AC"])
        self.assertLess(p["AC"], p["BC"])

    def test_negative_parameter_order(self):
        self.assertEqual(validate_family_parameter(-0.2), [])
        p = crossing_positions(-0.2)
        self.assertLess(p["BC"], p["AC"])
        self.assertLess(p["AC"], p["AB"])

    def test_zero_is_the_projected_triple_event(self):
        self.assertEqual(validate_family_parameter(0.0), [])
        self.assertEqual(set(crossing_positions(0.0).values()), {0.0})

    def test_six_endpoints_are_fixed(self):
        expected = {
            "A": ((-1, 0.0), (1, 0.0)),
            "B": ((-1, -1.0), (1, 1.0)),
            "C": ((-1, -2.0), (1, 2.0)),
        }
        self.assertEqual(endpoint_coordinates(), expected)

    def test_parameter_outside_proof_interval_is_rejected(self):
        self.assertTrue(validate_family_parameter(0.3))

if __name__ == "__main__":
    unittest.main()
