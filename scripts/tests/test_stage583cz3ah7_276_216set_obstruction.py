import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_276_216set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7276", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7276Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 216
        expected = ah.C(m, 216) - sum((215-r)*ah.C(m, r) for r in range(2, 215))
        self.assertEqual(ah.deficit(216, m), expected)

    def test_delta_identity(self):
        for m in range(216, 316):
            expected = ah.C(m, 216)-ah.C(m, 215)-sum(ah.C(m, r) for r in range(2, 215))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(216, 645)))
        self.assertGreater(ah.delta(645), 0)
        self.assertEqual(min(m for m in range(216, 2000) if ah.delta(m) > 0), 645)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(645, 661):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 215), ah.delta(m)*ah.C(m+1, 215))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(645), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(644)

if __name__ == "__main__":
    unittest.main()
