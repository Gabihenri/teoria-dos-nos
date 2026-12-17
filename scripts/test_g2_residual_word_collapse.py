#!/usr/bin/env python3
"""Regression tests for signed-word bookkeeping in the G2 exceptional collapse."""
import unittest

from verify_g2_residual_word_collapse import G2Collapse, verify_both_signs


class G2ResidualWordTests(unittest.TestCase):
    def test_both_mirrors_and_reference_lengths(self):
        results = verify_both_signs()
        self.assertEqual(len(results), 8)
        for result in results:
            self.assertEqual(result["final_length"], result["L"])
            self.assertEqual(result["length_after_R3_R1_bookkeeping"], result["L"] - 2)
            self.assertEqual(result["opposite_sign_count"], 1)
            self.assertTrue(result["non_extreme"])

    def test_all_odd_lengths_through_31(self):
        for sign in ("+", "-"):
            for length in range(3, 32, 2):
                with self.subTest(sign=sign, length=length):
                    result = G2Collapse(sign, (sign,) * length).verify()
                    self.assertEqual(result["final_length"], length)
                    self.assertEqual(result["opposite_sign_count"], 1)

    def test_mirror_operation_preserves_counts(self):
        plus = G2Collapse("+", ("+",) * 9).verify()
        minus = G2Collapse("-", ("-",) *  9).verify()
        self.assertEqual(plus["final_length"], minus["final_length"])
        self.assertEqual(plus["residual_word"], "++++++++-")
        self.assertEqual(minus["residual_word"], "--------+")
        self.assertEqual(plus["opposite_sign_count"], minus["opposite_sign_count"])

    def test_source_figure_order_is_reverse_of_append_order(self):
        # The verifier appends the RII pair at the right end. The L=3
        # source figure writes the same linear word from the opposite end.
        for sign in ("+", "-"):
            for length in range(3, 32, 2):
                with self.subTest(sign=sign, length=length):
                    result = G2Collapse(sign, (sign,) * length).verify()
                    word = tuple(result["residual_word"])
                    self.assertEqual(tuple(reversed(word)),
                                     (("-" if sign == "+" else "+"),) + (sign,) * (length - 1))

    def test_even_length_is_rejected(self):
        with self.assertRaises(ValueError):
            G2Collapse("+", ("+",) * 4)

    def test_length_below_three_is_rejected(self):
        for length in (1, 2):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    G2Collapse("+", ("+",) * length)

    def test_nonhomogeneous_exceptional_input_is_rejected(self):
        with self.assertRaises(ValueError):
            G2Collapse("+", ("+", "-", "+"))


if __name__ == "__main__":
    unittest.main(verbosity=2)