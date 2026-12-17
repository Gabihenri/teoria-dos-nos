import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_273_213set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7273", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7273Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 213
        expected = ah.C(m, 213) - sum((212-r)*ah.C(m, r) for r in range(2, 212))
        self.assertEqual(ah.deficit(213, m), expected)

    def test_delta_identity(self):
        for m in range(213, 313):
            expected = ah.C(m, 213)-ah.C(m, 212)-sum(ah.C(m, r) for r in range(2, 212))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(213, 636)))
        self.assertGreater(ah.delta(636), 0)
        self.assertEqual(min(m for m in range(213, 2000) if ah.delta(m) > 0), 636)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(636, 652):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 212), ah.delta(m)*ah.C(m+1, 212))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(636), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(635)

if __name__ == "__main__":
    unittest.main()
