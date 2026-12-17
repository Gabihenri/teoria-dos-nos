import unittest

from scripts.verify_residual_twist_degree_obstruction import (
    audit,
    host_threshold,
    jvp_coefficients,
    residual_jones_polynomial,
    seed_smoothing_polynomial,
    skein_defect,
    verify_seed_skein_identity,
    verify_residual_skein_identity,
)


class ResidualTwistDegreeTests(unittest.TestCase):
    def test_seed_skein_determines_the_smoothing(self):
        self.assertEqual(seed_smoothing_polynomial(), {-1: -1, 5: -1})
        self.assertEqual(skein_defect(), {0: 1, 2: -1, 4: 1, 6: -1})
        self.assertTrue(verify_seed_skein_identity())

    def test_residual_skein_identity_at_multiple_lengths(self):
        for length in (3, 5, 7, 23, 51, 101):
            with self.subTest(length=length):
                self.assertTrue(verify_residual_skein_identity(length))
    def test_initial_polynomial(self):
        self.assertEqual(
            residual_jones_polynomial(1),
            {2: 1, 6: 1, 8: -1},
        )

    def test_recurrence_exact_for_length_three(self):
        self.assertEqual(
            residual_jones_polynomial(3),
            {2: 1, 4: -1, 6: 2, 8: -1, 10: 1, 12: -1},
        )

    def test_trefoil_host_threshold(self):
        self.assertEqual(host_threshold(3, 1), (9, 20, 23))

    def test_length_23_has_nonzero_order_51_layer(self):
        result = audit(23, 3, 1)
        self.assertEqual(result["jvp_degree"], 51)
        self.assertEqual(result["leading_jvp_vector"], (0, -1))
        self.assertTrue(result["conditional_conflict"])

    def test_even_length_rejected(self):
        with self.assertRaises(ValueError):
            residual_jones_polynomial(22)

    def test_negative_exponent_rejected(self):
        with self.assertRaises(ValueError):
            jvp_coefficients({-1: 1})


if __name__ == "__main__":
    unittest.main()
