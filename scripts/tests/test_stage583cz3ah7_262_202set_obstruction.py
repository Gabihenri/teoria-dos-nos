import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_262_202set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7262", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7262Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 202
        expected = ah.C(m, 202) - sum((201-r)*ah.C(m, r) for r in range(2, 201))
        self.assertEqual(ah.deficit(202, m), expected)

    def test_delta_identity(self):
        for m in range(202, 280):
            expected = ah.C(m, 202)-ah.C(m, 201)-sum(ah.C(m, r) for r in range(2, 201))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(202, 603)))
        self.assertGreater(ah.delta(603), 0)
        self.assertEqual(min(m for m in range(202, 1800) if ah.delta(m) > 0), 603)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(603, 619):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 201), ah.delta(m)*ah.C(m+1, 201))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(603), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(602)


if __name__ == "__main__":
    unittest.main()
