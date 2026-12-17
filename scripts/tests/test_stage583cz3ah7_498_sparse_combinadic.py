import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_498_sparse_combinadic import (
    encode_sparse_histogram, decode_sparse_histogram, rank_combination,
    unrank_combination, fixed_width_bits, verify
)


class TestAH498SparseCombinadic(unittest.TestCase):
    def test_combination_rank_round_trip(self):
        for n in range(1, 8):
            for k in range(n + 1):
                import itertools
                for items in itertools.combinations(range(n), k):
                    rank = rank_combination(items, n)
                    self.assertEqual(unrank_combination(rank, n, k), items)

    def test_histogram_round_trip(self):
        entries = ((0, 3), (2, 1), (5, 4))
        code = encode_sparse_histogram(entries, 7)
        self.assertEqual(decode_sparse_histogram(code, 7), entries)

    def test_invalid_support_rejected(self):
        with self.assertRaises(ValueError):
            encode_sparse_histogram(((2, 1), (2, 3)), 5)

    def test_empty_support_rejected_by_protocol(self):
        with self.assertRaises(ValueError):
            encode_sparse_histogram((), 5)

    def test_bit_width(self):
        self.assertEqual(fixed_width_bits(8), 3)
        self.assertEqual(fixed_width_bits(9), 4)

    def test_full_verifier(self):
        result = verify()
        self.assertTrue(result["exact_reconstruction"])
        self.assertGreater(result["exhaustive_histograms_checked"], 0)


if __name__ == "__main__":
    unittest.main()
