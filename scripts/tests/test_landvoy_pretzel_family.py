import unittest

from scripts.verify_landvoy_pretzel_family import (
    family_jones,
    family_member,
    family_summary,
)


class LandvoyPretzelFamilyTests(unittest.TestCase):
    def test_parameterization(self):
        self.assertEqual(family_member(-3), (-3, 5, 7))
        self.assertEqual(family_member(-5), (-5, 9, 11))

    def test_rejects_even_or_exception_parameter(self):
        for c in (-1, -2, 0, 2):
            with self.subTest(c=c):
                with self.assertRaises(ValueError):
                    family_member(c)

    def test_selected_members_have_nontrivial_jones(self):
        for c in (-3, -5, -7, -9, -11):
            with self.subTest(c=c):
                self.assertNotEqual(family_jones(c), {0: 1})

    def test_observed_span_law_on_selected_members(self):
        # Empirical finite-range check only; not asserted as a theorem.
        for c in (-3, -5, -7, -9, -11):
            with self.subTest(c=c):
                self.assertEqual(family_summary(c)["span"], -4 * c - 1)

    def test_exception_c_minus_one_is_unknot_jones(self):
        # P(-1,1,3) is the trivial knot, as stated by Landvoy.
        # The base calculator handles it directly.
        from scripts.verify_pretzel_kauffman_bracket import (
            normalized_jones_t, pretzel_bracket, writhe_pretzel
        )
        entries = (-1, 1, 3)
        w = writhe_pretzel(entries, (1, -1, -1))
        self.assertEqual(normalized_jones_t(pretzel_bracket(entries), w), {0: 1})


if __name__ == "__main__":
    unittest.main()
