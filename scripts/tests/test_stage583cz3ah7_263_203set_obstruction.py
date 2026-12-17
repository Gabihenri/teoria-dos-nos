import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_263_203set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7263", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7263Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 203
        expected = ah.C(m, 203) - sum((202-r)*ah.C(m, r) for r in range(2, 202))
        self.assertEqual(ah.deficit(203, m), expected)

    def test_delta_identity(self):
        for m in range(203, 275):
            expected = ah.C(m, 203)-ah.C(m, 202)-sum(ah.C(m, r) for r in range(2, 202))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(203, 606)))
        self.assertGreater(ah.delta(606), 0)
        self.assertEqual(min(m for m in range(203, 1800) if ah.delta(m) > 0), 606)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(606, 622):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 202), ah.delta(m)*ah.C(m+1, 202))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(606), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(605)


if __name__ == "__main__":
    unittest.main()
