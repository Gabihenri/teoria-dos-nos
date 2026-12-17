import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_492_lossless_radix_encoding import verify


class TestAH492LosslessRadixEncoding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_full_census(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(self.result["joint_pair_support_summed_over_classes"], 348)

    def test_radix_encoding_is_injective(self):
        self.assertTrue(self.result["all_pairs_decode_exactly"])
        self.assertTrue(self.result["no_support_collisions"])
        self.assertEqual(
            self.result["encoded_univariate_support_summed_over_classes"], 348
        )

    def test_encoding_is_not_claimed_as_compression(self):
        self.assertEqual(self.result["coefficient_count_reduction"], 0)
        self.assertGreater(self.result["radix_base"], self.result["max_first_coordinate"])


if __name__ == "__main__":
    unittest.main()
