import unittest
from fractions import Fraction as F

from scripts.oriented_crossing import determinant_sign


class TestSharedOrientedCrossingConvention(unittest.TestCase):
    def setUp(self):
        self.over = ((F(0), F(0)), (F(2), F(1)))
        self.under = ((F(0), F(0)), (F(1), F(3)))

    def test_base_sign(self):
        self.assertEqual(determinant_sign(*self.over, *self.under), 1)

    def test_reversing_only_over_strand_flips_sign(self):
        self.assertEqual(
            determinant_sign(self.over[1], self.over[0], *self.under), -1
        )

    def test_reversing_only_under_strand_flips_sign(self):
        self.assertEqual(
            determinant_sign(*self.over, self.under[1], self.under[0]), -1
        )

    def test_reversing_both_strands_preserves_sign(self):
        self.assertEqual(
            determinant_sign(
                self.over[1], self.over[0], self.under[1], self.under[0]
            ), 1
        )

    def test_orientation_preserving_quarter_turn_preserves_sign(self):
        transform = lambda p: (-p[1], p[0])
        a, b = map(transform, self.over)
        c, d = map(transform, self.under)
        self.assertEqual(determinant_sign(a, b, c, d), 1)

    def test_reflection_flips_sign(self):
        transform = lambda p: (-p[0], p[1])
        a, b = map(transform, self.over)
        c, d = map(transform, self.under)
        self.assertEqual(determinant_sign(a, b, c, d), -1)

    def test_positive_scaling_preserves_sign(self):
        transform = lambda p: (3*p[0], 3*p[1])
        a, b = map(transform, self.over)
        c, d = map(transform, self.under)
        self.assertEqual(determinant_sign(a, b, c, d), 1)

    def test_parallel_tangents_have_zero_determinant(self):
        self.assertEqual(
            determinant_sign((F(0),F(0)),(F(2),F(0)),
                             (F(1),F(1)),(F(3),F(1))), 0
        )


if __name__ == "__main__":
    unittest.main()
