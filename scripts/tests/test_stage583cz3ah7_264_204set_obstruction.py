import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_264_204set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7264", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7264Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 204
        expected = ah.C(m, 204) - sum((203-r)*ah.C(m, r) for r in range(2, 203))
        self.assertEqual(ah.deficit(204, m), expected)

    def test_delta_identity(self):
        for m in range(204, 280):
            expected = ah.C(m, 204)-ah.C(m, 203)-sum(ah.C(m, r) for r in range(2, 203))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(204, 609)))
        self.assertGreater(ah.delta(609), 0)
        self.assertEqual(min(m for m in range(204, 1900) if ah.delta(m) > 0), 609)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(609, 625):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 203), ah.delta(m)*ah.C(m+1, 203))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(609), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(608)


if __name__ == "__main__":
    unittest.main()
