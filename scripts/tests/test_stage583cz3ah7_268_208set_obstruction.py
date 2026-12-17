import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_268_208set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7268", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7268Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 208
        expected = ah.C(m, 208) - sum((207-r)*ah.C(m, r) for r in range(2, 207))
        self.assertEqual(ah.deficit(208, m), expected)

    def test_delta_identity(self):
        for m in range(208, 308):
            expected = ah.C(m, 208)-ah.C(m, 207)-sum(ah.C(m, r) for r in range(2, 207))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(208, 621)))
        self.assertGreater(ah.delta(621), 0)
        self.assertEqual(min(m for m in range(208, 2000) if ah.delta(m) > 0), 621)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(621, 637):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 207), ah.delta(m)*ah.C(m+1, 207))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(621), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(620)

if __name__ == "__main__":
    unittest.main()
