import unittest
import random
from thin_multicurves import (
    Line, g, is_thin, normalize, slope_key, theta_contains, theta_profile,
)


class ThinMulticurveTests(unittest.TestCase):
    def test_reference_0_vs_three_fifths(self):
        a, b = Line("0", 0, 0), Line("3/5", 0, 1)
        self.assertEqual(g(a, b), 0)
        self.assertEqual(g(b, a), -1)

    def test_symmetry_distinct_slopes(self):
        a, b = Line("2/3", 4, 0), Line("3/5", -2, 1)
        self.assertEqual(g(a, b) + g(b, a), -1)

    def test_same_slope_requires_mixed_types(self):
        a, b = Line("3/5", 0, 0), Line("3/5", 0, 1)
        self.assertTrue(is_thin([a], [b])[0])
        self.assertFalse(is_thin([a], [a])[0])

    def test_distinct_singletons_are_thin(self):
        self.assertTrue(is_thin([Line("0", 0, 0)],
                                [Line("3/5", 7, 1)])[0])

    def test_theta_membership(self):
        C = [Line("0", 0, 0), Line("3/5", 0, 1)]
        self.assertTrue(theta_contains(C, "3/5"))
        self.assertFalse(theta_contains(C, "1/2"))
        self.assertFalse(theta_contains(C, "0"))

    def test_projective_order_and_negative_slopes(self):
        self.assertLess(slope_key("inf"), slope_key("-2"))
        self.assertLess(slope_key("-2"), slope_key("-1"))
        # The cyclic order starts at 0; negative slopes occur after infinity.
        self.assertLess(slope_key("0"), slope_key("inf"))
        self.assertLess(slope_key("inf"), slope_key("-2"))
        self.assertLess(slope_key("-2"), slope_key("-1"))
        self.assertGreater(slope_key("-1"), slope_key("0"))
        self.assertEqual(g(Line("inf", 0, 0), Line("-1", 0, 0)), 0)
        self.assertEqual(g(Line("-1", 0, 0), Line("inf", 0, 0)), -1)

    def test_canonical_rational_slopes(self):
        self.assertEqual(Line("2/4", 0, 0).slope, "1/2")
        self.assertEqual(Line("-2/-4", 0, 0).slope, "1/2")
        self.assertEqual(Line("2/-4", 0, 0).slope, "-1/2")

    def test_mod_two_normalization_removes_duplicates(self):
        lines = [Line("3/5", 0, 0), Line("3/5", 2, 0)]
        self.assertEqual(len(normalize(lines, "Z/2")), 1)
        self.assertEqual(len(normalize(lines, "Z")), 2)

    def test_single_support_all_four_lemma_26_cases(self):
        self.assertEqual(theta_profile([Line("2/3", 0, 1)])["kind"], "all")
        self.assertEqual(theta_profile([Line("2/3", 0, 0)])["kind"], "punctured_circle")
        self.assertEqual(theta_profile([Line("2/3", 0, 0),
                                        Line("2/3", 1, 0)])["kind"], "empty")
        self.assertEqual(theta_profile([Line("2/3", 0, 1),
                                        Line("2/3", 1, 1)])["kind"], "single_point")

    def test_two_support_profile(self):
        C = [Line("0", 0, 0), Line("3/5", 0, 1)]
        profile = theta_profile(C)
        self.assertEqual(profile["kind"], "interval")
        self.assertEqual(profile["point_membership"], {"0": False, "3/5": True})
        self.assertEqual(profile["gaps"][0]["included"], False)
        self.assertEqual(profile["gaps"][1]["included"], True)

    def test_profile_has_point_and_gap_cells(self):
        C = [Line("0", 0, 1), Line("1/2", 0, 0)]
        profile = theta_profile(C)
        self.assertIn(profile["kind"], {"interval", "single_point", "two_points", "empty"})
        self.assertEqual(len(profile["gaps"]), 2)

    def test_exact_gap_sample(self):
        C = [Line("1/2", 0, 0), Line("2/3", 0, 1)]
        profile = theta_profile(C)
        for gap in profile["gaps"]:
            self.assertNotIn(gap["sample"], profile["support"])




    def test_s_rational_is_fiberwise(self):
        C = [Line("1/2", 0, 0), Line("1/2", 1, 0),
             Line("2/3", 0, 1)]
        self.assertTrue(__import__("thin_multicurves").is_s_rational(C, "1/2"))
        self.assertFalse(__import__("thin_multicurves").is_s_rational(C, "2/3"))

    def test_exceptional_definition_and_z2_absence(self):
        # Each one-slope fiber is consistent; cross-fiber gradings avoid 0
        # in both directions for this Z-valued example.
        C = [Line("0", 0, 0), Line("1", 2, 0)]
        self.assertTrue(__import__("thin_multicurves").is_exceptional(C, "Z"))
        self.assertFalse(__import__("thin_multicurves").is_exceptional(C, "Z/2"))

    def test_trivial_line_set(self):
        self.assertTrue(__import__("thin_multicurves").is_trivial(
            [Line("1/2", 0, 1), Line("1/2", 1, 1)]))
        self.assertFalse(__import__("thin_multicurves").is_trivial(
            [Line("1/2", 0, 0)]))

    def test_gluing_theorem_certificate_matches_definition(self):
        C = [Line("0", 0, 0)]
        D = [Line("1/2", 0, 0)]
        certificate = __import__("thin_multicurves").thin_gluing_certificate(C, D)
        self.assertTrue(certificate["theorem_applicable"])
        self.assertTrue(certificate["cross_check"])
        self.assertEqual(certificate["thin"], certificate["theorem_prediction"])

    def test_same_single_support_union_checks_complement(self):
        C = [Line("0", 0, 0)]
        D = [Line("0", 1, 0)]
        certificate = __import__("thin_multicurves").thin_gluing_certificate(C, D)
        self.assertTrue(certificate["theorem_applicable"])
        self.assertFalse(certificate["theta_union_covers"])
        self.assertTrue(certificate["cross_check"])



    def test_shared_boundary_requires_one_rational_fiber(self):
        C = [Line("-1", 0, 1), Line("1/2", 1, 1), Line("1", 1, 1)]
        D = [Line("inf", -1, 0), Line("1", -1, 1)]
        certificate = __import__("thin_multicurves").thin_gluing_certificate(C, D)
        self.assertTrue(certificate["theta_union_covers"])
        self.assertEqual(certificate["common_boundary"], ["1"])
        self.assertFalse(certificate["boundary_checks"]["1"])
        self.assertFalse(certificate["thin"])
        self.assertTrue(certificate["cross_check"])

    def test_shared_boundary_passes_if_one_fiber_is_rational(self):
        C = [Line("-1", 0, 1), Line("1/2", 1, 1), Line("1", 1, 1)]
        D = [Line("inf", -1, 0), Line("1", -1, 0)]
        certificate = __import__("thin_multicurves").thin_gluing_certificate(C, D)
        self.assertTrue(certificate["theta_union_covers"])
        self.assertEqual(certificate["common_boundary"], ["1"])
        self.assertTrue(certificate["boundary_checks"]["1"])
        self.assertTrue(certificate["thin"])
        self.assertTrue(certificate["cross_check"])

    def test_deterministic_gluing_crosscheck_sample(self):
        rng = random.Random(20261214)
        slopes = ["-1", "0", "1/2", "1", "inf"]
        universe = [Line(s, grade, eps) for s in slopes
                    for grade in (-1, 0, 1) for eps in (0, 1)]
        for group in ("Z", "Z/2"):
            for _ in range(250):
                C = rng.sample(universe, rng.randint(1, 4))
                D = rng.sample(universe, rng.randint(1, 4))
                certificate = __import__("thin_multicurves").thin_gluing_certificate(
                    C, D, group)
                if certificate["theorem_applicable"]:
                    self.assertTrue(certificate["cross_check"],
                                    msg=(group, C, D, certificate))



    def test_pretzel_2_minus3_published_khovanov_multicurve(self):
        module = __import__("thin_multicurves")
        # Table 1, Thin Links and Conway Spheres:
        # special slope infinity and rational slope -2, both delta_- = -1.
        pretzel = [Line("inf", -1, 1), Line("-2", -1, 0)]
        rational_zero = [Line("0", 0, 0)]
        for group in ("Z", "Z/2"):
            profile = theta_profile(pretzel, group)
            self.assertEqual(profile["kind"], "interval")
            self.assertEqual(profile["point_membership"], {"-2": False, "inf": True})
            self.assertEqual(
                [(gap["start"], gap["end"], gap["included"])
                 for gap in profile["gaps"]],
                [("inf", "-2", False), ("-2", "inf", True)],
            )
            self.assertEqual(module.theta_boundary(pretzel, group), {"-2", "inf"})
            self.assertFalse(module.is_exceptional(pretzel, group))
            self.assertTrue(theta_contains(pretzel, "0", group))
            certificate = module.thin_gluing_certificate(
                rational_zero, pretzel, group)
            self.assertTrue(certificate["theorem_applicable"])
            self.assertTrue(certificate["theta_union_covers"])
            self.assertTrue(certificate["thin"])
            self.assertTrue(certificate["cross_check"])


    def test_figure_eight_tangle_T41_khovanov_multicurve(self):
        module = __import__("thin_multicurves")
        # Table 1: two special infinity components in adjacent delta_- grades,
        # and one rational slope-4 component in delta_-=3.
        t41 = [
            Line("inf", 3, 1),
            Line("inf", 4, 1),
            Line("4", 3, 0),
        ]
        for group in ("Z", "Z/2"):
            profile = theta_profile(t41, group)
            self.assertEqual(profile["kind"], "single_point")
            self.assertEqual(profile["point_membership"],
                             {"4": False, "inf": True})
            self.assertEqual(
                [(gap["start"], gap["end"], gap["included"])
                 for gap in profile["gaps"]],
                [("4", "inf", False), ("inf", "4", False)],
            )
            self.assertEqual(module.theta_boundary(t41, group), {"inf"})
            self.assertFalse(module.is_exceptional(t41, group))
            self.assertTrue(is_thin([Line("inf", 0, 0)], t41, group)[0])
            self.assertFalse(is_thin([Line("0", 0, 0)], t41, group)[0])


    def test_Tb_table2_has_no_thin_fillings(self):
        module = __import__("thin_multicurves")
        # Table 2, after converting delta_| to delta_- on positive slopes:
        # delta_- = delta_| + 1/2. A global shift by -1/2 makes all
        # gradings integral and does not affect thinness.
        tb = [
            Line("inf", 5, 1), Line("inf", 4, 1), Line("inf", 3, 1),
            Line("4", 3, 1), Line("4", 4, 1),
            Line("15/4", 3, 0),
        ]
        for group in ("Z", "Z/2"):
            profile = theta_profile(tb, group)
            self.assertEqual(profile["kind"], "empty")
            self.assertTrue(profile["point_membership"])
            self.assertFalse(any(profile["point_membership"].values()))
            self.assertTrue(profile["gaps"])
            self.assertFalse(any(gap["included"] for gap in profile["gaps"]))
            self.assertFalse(module.is_exceptional(tb, group))
            self.assertFalse(theta_contains(tb, "0", group))
            self.assertFalse(theta_contains(tb, "inf", group))
            self.assertFalse(theta_contains(tb, "4", group))
            self.assertFalse(theta_contains(tb, "15/4", group))

    def test_published_example_217_exceptional_fallback(self):
        # The two sets are exceptional; direct Definition 2.3 decides them.
        C = [Line("0", 0, 0), Line("inf", 1, 1)]
        D_equal = [Line("inf", 0, 0), Line("0", 2, 1)]
        D_unequal = [Line("inf", 0, 0), Line("0", 3, 1)]
        module = __import__("thin_multicurves")
        self.assertTrue(module.is_exceptional(C))
        self.assertTrue(module.is_exceptional(D_equal))
        equal = module.thin_gluing_certificate(C, D_equal)
        unequal = module.thin_gluing_certificate(C, D_unequal)
        self.assertFalse(equal["theorem_applicable"])
        self.assertEqual(equal["method"], "direct_definition")
        self.assertTrue(equal["thin"])
        self.assertFalse(unequal["thin"])

    def test_both_exceptional_falls_back_to_definition(self):
        C = [Line("0", 0, 0), Line("1", 2, 0)]
        D = [Line("1/2", 0, 0), Line("inf", 2, 0)]
        certificate = __import__("thin_multicurves").thin_gluing_certificate(C, D)
        self.assertFalse(certificate["theorem_applicable"])
        self.assertEqual(certificate["method"], "direct_definition")


if __name__ == "__main__":
    unittest.main()
