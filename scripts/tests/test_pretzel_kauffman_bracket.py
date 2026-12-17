import unittest

from scripts.verify_pretzel_kauffman_bracket import (
    pretzel_bracket,
    q_integer,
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

    def test_bracket_exponent_span(self):
        result = pretzel_bracket((-3, 5, 7))
        self.assertEqual(max(result) - min(result), 48)
        self.assertEqual((max(result) - min(result)) // 4, 12)

    def test_mirror_reflection_of_bracket_exponents(self):
        original = pretzel_bracket((-3, 5, 7))
        mirror = pretzel_bracket((3, -5, -7))
        self.assertEqual(
            { -e: c for e, c in original.items()},
            mirror,
        )


if __name__ == "__main__":
    unittest.main()
