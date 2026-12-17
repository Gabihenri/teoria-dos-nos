import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_256_196set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7256", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7256Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 196
        expected = ah.C(m, 196) - sum((195-r)*ah.C(m, r) for r in range(2, 195))
        self.assertEqual(ah.deficit(196, m), expected)

    def test_delta_identity(self):
        for m in range(196, 230):
            expected = ah.C(m, 196)-ah.C(m, 195)-sum(ah.C(m, r) for r in range(2, 195))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(196, 585)))
        self.assertGreater(ah.delta(585), 0)
        self.assertEqual(min(m for m in range(196, 1200) if ah.delta(m) > 0), 585)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(585, 600):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 195), ah.delta(m)*ah.C(m+1, 195))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(585), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(584)


if __name__ == "__main__":
    unittest.main()
