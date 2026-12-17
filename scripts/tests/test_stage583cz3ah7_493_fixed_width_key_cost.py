import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_493_fixed_width_key_cost import verify


class TestAH493FixedWidthKeyCost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_bit_widths(self):
        self.assertEqual(self.result["bivariate_fixed_width_bits_per_key"], 8)
        self.assertEqual(self.result["radix_fixed_width_bits_per_key"], 7)

    def test_exact_saving(self):
        self.assertEqual(self.result["support_keys_summed_over_classes"], 348)
        self.assertEqual(self.result["total_saved_bits"], 348)
        self.assertEqual(self.result["total_saved_bytes_equivalent"], 43.5)

    def test_scope_is_explicit(self):
        self.assertFalse(self.result["multiplicity_and_class_metadata_included"])
        self.assertIn("no claim about JSON", self.result["claim_scope"])


if __name__ == "__main__":
    unittest.main()
