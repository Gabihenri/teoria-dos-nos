import unittest

from scripts.verify_pretzel_kauffman_bracket import (
    divide_bracket_by_delta,
    normalized_jones_t,
    pretzel_bracket,
    q_integer,
    writhe_pretzel,
)


class PretzelKauffmanBracketTests(unittest.TestCase):
    def test_quantum_integer_small_values(self):
        self.assertEqual(q_integer(1), {-1: 1})
        self.assertEqual(q_integer(-1), {1: 1})
        self.assertEqual(q_integer(0), {})

    def test_p_minus_3_5_7_exact_bracket(self):
        self.assertEqual(
            pretzel_bracket((-3, 5, 7)),
            {
                23: 1, 11: -1, 7: -1, -1: -1,
                -5: 1, -13: 1, -17: 1, -25: 1,
            },
        )

    def test_bracket_divisible_by_delta(self):
        bracket = pretzel_bracket((-3, 5, 7))
        quotient = divide_bracket_by_delta(bracket)
        self.assertEqual(
            quotient,
            {
                -23: -1, -19: 1, -15: -2, -11: 1,
                -7: -1, 1: 1, 5: -1, 9: 2,
                13: -1, 17: 1, 21: -1,
            },
        )

    def test_writhe_for_admissible_orientation(self):
        self.assertEqual(writhe_pretzel((-3, 5, 7), (1, -1, -1)), -9)

    def test_normalized_jones_polynomial(self):
        bracket = pretzel_bracket((-3, 5, 7))
        self.assertEqual(
            normalized_jones_t(bracket, -9),
            {
                -1: 1, -2: -1, -3: 2, -4: -1, -5: 1,
                -7: -1, -8: 1, -9: -2, -10: 1, -11: -1, -12: 1,
            },
        )

    def test_jones_span_is_eleven_for_unknot_one_normalization(self):
        jones = normalized_jones_t(pretzel_bracket((-3, 5, 7)), -9)
        self.assertEqual(max(jones) - min(jones), 11)


if __name__ == "__main__":
    unittest.main()
