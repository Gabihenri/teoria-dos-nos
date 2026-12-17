import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_267_207set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7267", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7267Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 207
        expected = ah.C(m, 207) - sum((206-r)*ah.C(m, r) for r in range(2, 206))
        self.assertEqual(ah.deficit(207, m), expected)

    def test_delta_identity(self):
        for m in range(207, 307):
            expected = ah.C(m, 207)-ah.C(m, 206)-sum(ah.C(m, r) for r in range(2, 206))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(207, 618)))
        self.assertGreater(ah.delta(618), 0)
        self.assertEqual(min(m for m in range(207, 2000) if ah.delta(m) > 0), 618)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(618, 634):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 206), ah.delta(m)*ah.C(m+1, 206))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(618), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(617)

if __name__ == "__main__":
    unittest.main()
