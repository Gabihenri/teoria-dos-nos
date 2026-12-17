import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_278_218set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7278", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7278Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 218
        expected = ah.C(m, 218) - sum((217-r)*ah.C(m, r) for r in range(2, 217))
        self.assertEqual(ah.deficit(218, m), expected)

    def test_delta_identity(self):
        for m in range(218, 318):
            expected = ah.C(m, 218)-ah.C(m, 217)-sum(ah.C(m, r) for r in range(2, 217))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(218, 651)))
        self.assertGreater(ah.delta(651), 0)
        self.assertEqual(min(m for m in range(218, 2000) if ah.delta(m) > 0), 651)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(651, 667):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 217), ah.delta(m)*ah.C(m+1, 217))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(651), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(650)

if __name__ == "__main__":
    unittest.main()
