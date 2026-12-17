import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_499_sparse_census import verify, rank_bytes


class TestAH499SparseCensus(unittest.TestCase):
    def test_rank_bytes_fixed_width(self):
        self.assertEqual(rank_bytes(5, 8), "BQ==")
        self.assertEqual(rank_bytes(0, 1), "")

    def test_real_census_reconstruction_and_comparison(self):
        result = verify()
        self.assertEqual(result["valid_directed_exchanges"], 828696)
        self.assertEqual(result["incidence_classes"], 8)
        self.assertEqual(result["aggregate_support_terms"], 348)
        self.assertTrue(result["exact_reconstruction_all_classes"])
        self.assertGreater(result["sum_fixed_width_rank_bits"], 0)
        self.assertGreater(result["radix_json_bytes"], 0)
        self.assertGreater(result["sparse_json_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
