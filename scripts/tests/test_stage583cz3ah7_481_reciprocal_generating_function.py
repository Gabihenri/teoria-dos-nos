import json
import sys
import unittest
from pathlib import Path


class TestReciprocalGeneratingFunction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from scripts.verify_stage583cz3ah7_481_reciprocal_generating_function import verify
        cls.result = verify()

    def test_laurent_reciprocity_and_total(self):
        self.assertTrue(self.result["reciprocal_identity_P_z_equals_P_z_inverse"])
        self.assertTrue(self.result["P_at_1_equals_828696"])
        self.assertEqual(self.result["directed_valid_exchanges"], 828696)
        self.assertEqual(self.result["support_min"], -8)
        self.assertEqual(self.result["support_max"], 8)

    def test_exact_coefficients(self):
        self.assertEqual(self.result["positive_exponent_coefficients"], {
            "1": 84512, "2": 94504, "3": 91136, "4": 50960,
            "5": 24848, "6": 10272, "7": 1408, "8": 432,
        })

    def test_exact_moments(self):
        self.assertEqual(self.result["odd_moments_orders_1_3_5_7"],
                         {"1": 0, "3": 0, "5": 0, "7": 0})
        self.assertEqual(self.result["even_moments_orders_2_4_6_8"], {
            "2": 6371488, "4": 112033888,
            "6": 2855399008, "8": 92571596128,
        })


if __name__ == "__main__":
    unittest.main()
