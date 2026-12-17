import unittest

from scripts.verify_carmi_cohen_residual_degree import (
    residual_polynomial, smoothing_correction, summary,
    unknot_anchor_residual, unknot_anchor_summary,
    anchor_twist_residual, unlink_smoothing_correction,
)


class ResidualDegreeAuditTests(unittest.TestCase):
    def test_unlink_smoothing_keeps_anchor_polynomial_constant(self):
        correction = unlink_smoothing_correction()
        self.assertEqual(correction, {0: 1, 4: -1})
        for m in range(0, 51):
            with self.subTest(m=m):
                self.assertEqual(anchor_twist_residual(m, correction), {0: 1})

    def test_unknot_anchor_recurrence_and_unbounded_degree(self):
        for m in range(0, 51):
            with self.subTest(m=m):
                result = unknot_anchor_summary(m)
                if m == 0:
                    self.assertEqual(result["degree_p"], 0)
                    self.assertEqual(result["b_leading"], 0)
                else:
                    self.assertEqual(result["degree_p"], 4 * m + 3)
                    self.assertEqual(result["b_leading"], -1)

    def test_unknot_anchor_rejects_negative_twist_count(self):
        with self.assertRaises(ValueError):
            unknot_anchor_residual(-1)

    def test_skein_smoothing_term(self):
        self.assertEqual(
            smoothing_correction(),
            {2: 1, 4: -1, 6: 1, 8: -1},
        )

    def test_reported_degrees_and_leading_coefficients(self):
        for L, degree in ((1, 7), (3, 11), (5, 15), (23, 51)):
            with self.subTest(L=L):
                result = summary(L)
                self.assertEqual(result["degree_p"], degree)
                self.assertEqual(result["b_leading"], -1)

    def test_general_degree_law_on_all_odd_lengths_through_101(self):
        for L in range(1, 102, 2):
            with self.subTest(L=L):
                result = summary(L)
                self.assertEqual(result["degree_p"], 2 * L + 5)
                self.assertEqual(result["b_leading"], -1)

    def test_rejects_even_or_nonpositive_length(self):
        for L in (-1, 0, 2, 4):
            with self.subTest(L=L):
                with self.assertRaises(ValueError):
                    residual_polynomial(L)


if __name__ == "__main__":
    unittest.main()
