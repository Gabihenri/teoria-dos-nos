import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_260_200set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7260", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7260Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 200
        expected = ah.C(m, 200) - sum((199-r)*ah.C(m, r) for r in range(2, 199))
        self.assertEqual(ah.deficit(200, m), expected)

    def test_delta_identity(self):
        for m in range(200, 260):
            expected = ah.C(m, 200)-ah.C(m, 199)-sum(ah.C(m, r) for r in range(2, 199))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(200, 597)))
        self.assertGreater(ah.delta(597), 0)
        self.assertEqual(min(m for m in range(200, 1600) if ah.delta(m) > 0), 597)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(597, 612):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 199), ah.delta(m)*ah.C(m+1, 199))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(597), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(596)


if __name__ == "__main__":
    unittest.main()
