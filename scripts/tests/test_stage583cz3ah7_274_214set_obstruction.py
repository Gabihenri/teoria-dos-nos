import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_274_214set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7274", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7274Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 214
        expected = ah.C(m, 214) - sum((213-r)*ah.C(m, r) for r in range(2, 213))
        self.assertEqual(ah.deficit(214, m), expected)

    def test_delta_identity(self):
        for m in range(214, 314):
            expected = ah.C(m, 214)-ah.C(m, 213)-sum(ah.C(m, r) for r in range(2, 213))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(214, 639)))
        self.assertGreater(ah.delta(639), 0)
        self.assertEqual(min(m for m in range(214, 2000) if ah.delta(m) > 0), 639)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(639, 655):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 213), ah.delta(m)*ah.C(m+1, 213))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(639), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(638)

if __name__ == "__main__":
    unittest.main()
