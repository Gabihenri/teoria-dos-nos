import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_279_219set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7279", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7279Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 219
        expected = ah.C(m, 219) - sum((218-r)*ah.C(m, r) for r in range(2, 218))
        self.assertEqual(ah.deficit(219, m), expected)

    def test_delta_identity(self):
        for m in range(219, 319):
            expected = ah.C(m, 219)-ah.C(m, 218)-sum(ah.C(m, r) for r in range(2, 218))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(219, 654)))
        self.assertGreater(ah.delta(654), 0)
        self.assertEqual(min(m for m in range(219, 2000) if ah.delta(m) > 0), 654)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(654, 670):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 218), ah.delta(m)*ah.C(m+1, 218))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(654), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(653)

if __name__ == "__main__":
    unittest.main()
