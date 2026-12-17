import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_257_197set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7257", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7257Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 197
        expected = ah.C(m, 197) - sum((196-r)*ah.C(m, r) for r in range(2, 196))
        self.assertEqual(ah.deficit(197, m), expected)

    def test_delta_identity(self):
        for m in range(197, 240):
            expected = ah.C(m, 197)-ah.C(m, 196)-sum(ah.C(m, r) for r in range(2, 196))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(197, 588)))
        self.assertGreater(ah.delta(588), 0)
        self.assertEqual(min(m for m in range(197, 1300) if ah.delta(m) > 0), 588)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(588, 603):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 196), ah.delta(m)*ah.C(m+1, 196))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(588), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(587)


if __name__ == "__main__":
    unittest.main()
