import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_487_general_even_degree_count import (
    counts_for_even_degree, cumulative_counts
)


class TestAH487GeneralEvenDegreeCount(unittest.TestCase):
    def test_degrees_two_to_eight(self):
        expected = [(2, 24, 14, 10), (4, 40, 22, 18),
                    (6, 56, 30, 26), (8, 72, 38, 34)]
        for n, raw, independent, reconstructed in expected:
            row = counts_for_even_degree(n)
            self.assertEqual((row["raw_positions"], row["independent_positions"],
                              row["reconstructed_positions"]),
                             (raw, independent, reconstructed))

    def test_cumulative_r_four(self):
        row = cumulative_counts(4)
        self.assertEqual(row["raw_positions"], 192)
        self.assertEqual(row["independent_positions"], 104)
        self.assertEqual(row["reconstructed_positions"], 88)
        self.assertTrue(row["identity_holds"])

    def test_formula_for_many_degrees(self):
        for r in range(1, 101):
            row = cumulative_counts(r)
            self.assertEqual(row["raw_positions"], 8 * r * (r + 2))
            self.assertEqual(row["independent_positions"], 4 * r * r + 10 * r)
            self.assertEqual(row["reconstructed_positions"], 4 * r * r + 6 * r)

    def test_reject_odd_degree(self):
        with self.assertRaises(ValueError):
            counts_for_even_degree(3)


if __name__ == "__main__":
    unittest.main()
