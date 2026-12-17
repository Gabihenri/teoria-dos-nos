import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_266_206set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7266", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7266Tests(unittest.TestCase):
    def test_deficit_definition_at_boundary(self):
        m = 206
        expected = ah.C(m, 206) - sum((205-r)*ah.C(m, r) for r in range(2, 205))
        self.assertEqual(ah.deficit(206, m), expected)

    def test_delta_identity(self):
        for m in range(206, 286):
            expected = ah.C(m, 206)-ah.C(m, 205)-sum(ah.C(m, r) for r in range(2, 205))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(206, 615)))
        self.assertGreater(ah.delta(615), 0)
        self.assertEqual(min(m for m in range(206, 2000) if ah.delta(m) > 0), 615)

    def test_normalized_monotonicity_exact_cross_products(self):
        for m in range(615, 631):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 205), ah.delta(m)*ah.C(m+1, 205))

    def test_conditional_bound_domain(self):
        self.assertGreater(ah.conditional_bound(615), 0)
        with self.assertRaises(ValueError):
            ah.conditional_bound(614)


if __name__ == "__main__":
    unittest.main()
