import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_261_201set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7261", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7261Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 201
        expected = ah.C(m, 201) - sum((200-r)*ah.C(m, r) for r in range(2, 200))
        self.assertEqual(ah.deficit(201, m), expected)

    def test_delta_identity(self):
        for m in range(201, 270):
            expected = ah.C(m, 201)-ah.C(m, 200)-sum(ah.C(m, r) for r in range(2, 200))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(201, 600)))
        self.assertGreater(ah.delta(600), 0)
        self.assertEqual(min(m for m in range(201, 1700) if ah.delta(m) > 0), 600)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(600, 616):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 200), ah.delta(m)*ah.C(m+1, 200))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(600), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(599)


if __name__ == "__main__":
    unittest.main()
