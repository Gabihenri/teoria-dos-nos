import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_259_199set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7259", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7259Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 199
        expected = ah.C(m, 199) - sum((198-r)*ah.C(m, r) for r in range(2, 198))
        self.assertEqual(ah.deficit(199, m), expected)

    def test_delta_identity(self):
        for m in range(199, 250):
            expected = ah.C(m, 199)-ah.C(m, 198)-sum(ah.C(m, r) for r in range(2, 198))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(199, 594)))
        self.assertGreater(ah.delta(594), 0)
        self.assertEqual(min(m for m in range(199, 1500) if ah.delta(m) > 0), 594)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(594, 609):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 198), ah.delta(m)*ah.C(m+1, 198))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(594), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(593)


if __name__ == "__main__":
    unittest.main()
