import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_265_205set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7265", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7265Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 205
        expected = ah.C(m, 205) - sum((204-r)*ah.C(m, r) for r in range(2, 204))
        self.assertEqual(ah.deficit(205, m), expected)

    def test_delta_identity(self):
        for m in range(205, 285):
            expected = ah.C(m, 205)-ah.C(m, 204)-sum(ah.C(m, r) for r in range(2, 204))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(205, 612)))
        self.assertGreater(ah.delta(612), 0)
        self.assertEqual(min(m for m in range(205, 2000) if ah.delta(m) > 0), 612)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(612, 628):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 204), ah.delta(m)*ah.C(m+1, 204))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(612), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(611)


if __name__ == "__main__":
    unittest.main()
