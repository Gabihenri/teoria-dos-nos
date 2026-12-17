import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_272_212set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7272", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7272Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 212
        expected = ah.C(m, 212) - sum((211-r)*ah.C(m, r) for r in range(2, 211))
        self.assertEqual(ah.deficit(212, m), expected)

    def test_delta_identity(self):
        for m in range(212, 312):
            expected = ah.C(m, 212)-ah.C(m, 211)-sum(ah.C(m, r) for r in range(2, 211))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(212, 633)))
        self.assertGreater(ah.delta(633), 0)
        self.assertEqual(min(m for m in range(212, 2000) if ah.delta(m) > 0), 633)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(633, 649):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 211), ah.delta(m)*ah.C(m+1, 211))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(633), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(632)

if __name__ == "__main__":
    unittest.main()
