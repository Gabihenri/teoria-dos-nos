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
        self.assertEqual(seed_smoothing_polynomial(), {1: -1, 5: -1})
        self.assertEqual(skein_defect(), {0: 1, 2: -1, 4: 1, 6: -1})
        self.assertTrue(verify_seed_skein_identity())

    def test_residual_skein_identity_at_multiple_lengths(self):
        for length in (3, 5, 7, 23, 51, 101):
            with self.subTest(length=length):
                self.assertTrue(verify_residual_skein_identity(length))
    def test_unknot_anchored_growth_defect_factorization(self):
        from scripts.verify_residual_twist_degree_obstruction import (
            anchored_growth_defect, anchored_growth_defect_factorization,
        )
        expected = {0: -1, 2: 1, 6: 1, 8: -1}
        self.assertEqual(anchored_growth_defect(), expected)
        self.assertEqual(anchored_growth_defect_factorization(), expected)

    def test_locked_state_growth_exceeds_direct_state_cap(self):
        from scripts.verify_residual_twist_degree_obstruction import locked_state_growth_audit
        result = locked_state_growth_audit(7)
        self.assertEqual(result['jvp_degree'], 21)
        self.assertEqual(result['leading_jvp_vector'], (0, 1))
        self.assertTrue(result['cannot_be_cancelled_by_direct_combination'])

    def test_locked_state_growth_is_unbounded_for_odd_lengths(self):
        from scripts.verify_residual_twist_degree_obstruction import locked_state_growth_audit
        for length in (7, 9, 11, 23, 51):
            with self.subTest(length=length):
                result = locked_state_growth_audit(length)
                self.assertEqual(result['jvp_degree'], 2 * length + 7)
                self.assertEqual(result['leading_jvp_vector'], (0, 1))
                self.assertTrue(result['cannot_be_cancelled_by_direct_combination'])
    def test_closed_form_residual_recurrence_for_multiple_m(self):
        from scripts.verify_residual_twist_degree_obstruction import (
            anchored_residual_closed_form, anchored_residual_polynomial,
            verify_anchored_operator_difference,
        )
        for m in range(0, 10):
            with self.subTest(m=m):
                self.assertEqual(anchored_residual_closed_form(m), anchored_residual_polynomial(m))
                self.assertTrue(verify_anchored_operator_difference(m))

    def test_locked_operator_difference_is_exact(self):
        from scripts.verify_residual_twist_degree_obstruction import (
            locked_state_difference, locked_state_growth_parameter,
            add_x, verify_locked_operator_difference,
        )
        for m in range(0, 10):
            with self.subTest(m=m):
                self.assertTrue(verify_locked_operator_difference(m))
                self.assertEqual(
                    add_x(locked_state_growth_parameter(m + 1),
                          locked_state_growth_parameter(m), scale=-1),
                    locked_state_difference(m),
                )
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
