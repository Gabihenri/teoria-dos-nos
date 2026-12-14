import unittest
from thin_multicurves import Line, g, is_thin, normalize, theta_contains


class ThinMulticurveTests(unittest.TestCase):
    def test_reference_0_vs_three_fifths(self):
        a = Line("0", 0, 0)
        b = Line("3/5", 0, 1)
        self.assertEqual(g(a, b), 0)
        self.assertEqual(g(b, a), -1)

    def test_symmetry_distinct_slopes(self):
        a = Line("2/3", 4, 0)
        b = Line("3/5", -2, 1)
        self.assertEqual(g(a, b) + g(b, a), -1)

    def test_same_slope_requires_mixed_types(self):
        rational = Line("3/5", 0, 0)
        special = Line("3/5", 0, 1)
        self.assertTrue(is_thin([rational], [special])[0])
        self.assertFalse(is_thin([rational], [rational])[0])

    def test_distinct_singletons_are_thin(self):
        self.assertTrue(is_thin([Line("0", 0, 0)],
                                [Line("3/5", 7, 1)])[0])

    def test_theta_membership(self):
        C = [Line("0", 0, 0), Line("3/5", 0, 1)]
        self.assertTrue(theta_contains(C, "3/5"))
        self.assertFalse(theta_contains(C, "1/2"))
        self.assertFalse(theta_contains(C, "0"))

    def test_projective_order_across_infinity(self):
        self.assertEqual(g(Line("inf", 0, 0), Line("-1", 0, 0)), 0)
        self.assertEqual(g(Line("-1", 0, 0), Line("inf", 0, 0)), -1)

    def test_mod_two_normalization_removes_duplicates(self):
        lines = [Line("3/5", 0, 0), Line("3/5", 2, 0)]
        self.assertEqual(len(normalize(lines, "Z/2")), 1)
        self.assertEqual(len(normalize(lines, "Z")), 2)


if __name__ == "__main__":
    unittest.main()
