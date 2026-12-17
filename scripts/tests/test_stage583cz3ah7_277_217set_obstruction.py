import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_277_217set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7277", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7277Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 217
        expected = ah.C(m, 217) - sum((216-r)*ah.C(m, r) for r in range(2, 216))
        self.assertEqual(ah.deficit(217, m), expected)

    def test_delta_identity(self):
        for m in range(217, 317):
            expected = ah.C(m, 217)-ah.C(m, 216)-sum(ah.C(m, r) for r in range(2, 216))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(217, 648)))
        self.assertGreater(ah.delta(648), 0)
        self.assertEqual(min(m for m in range(217, 2000) if ah.delta(m) > 0), 648)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(648, 664):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 216), ah.delta(m)*ah.C(m+1, 216))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(648), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(647)

if __name__ == "__main__":
    unittest.main()
