import unittest

from scripts.verify_carmi_cohen_g2_bracket import (
    ACTUAL_PICTURED_ENDPOINT,
    CLAIMED_FIXED_CLASP,
    INITIAL,
    bracket,
    span,
    validate_pd,
)


class CarmiCohenG2BracketTests(unittest.TestCase):
    def test_exact_initial_bracket_and_span(self):
        self.assertEqual(
            bracket(INITIAL),
            {-15: 1, -11: -1, -7: 2, -3: -1, 1: 2, 5: -1},
        )
        self.assertEqual(span(bracket(INITIAL)), 20)

    def test_claimed_fixed_clasp_endpoint(self):
        self.assertEqual(bracket(CLAIMED_FIXED_CLASP), {-5: 1, -1: 1})
        self.assertEqual(span(bracket(CLAIMED_FIXED_CLASP)), 4)

    def test_actual_pictured_endpoint_is_monomial_shift(self):
        initial = bracket(INITIAL)
        actual = bracket(ACTUAL_PICTURED_ENDPOINT)
        self.assertEqual(actual, {e + 6: c for e, c in initial.items()})
        self.assertEqual(span(actual), span(initial))

    def test_rejects_invalid_edge_incidence(self):
        with self.assertRaises(ValueError):
            validate_pd(((0, 1, 2, 3),))


if __name__ == "__main__":
    unittest.main()
