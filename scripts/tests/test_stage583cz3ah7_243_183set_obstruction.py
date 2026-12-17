import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_243_183set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7243", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7243Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(183, 183), 1 - sum((182-r)*ah.C(183,r) for r in range(2,182)))
        self.assertEqual(ah.deficit(183, 182), -sum((182-r)*ah.C(182,r) for r in range(2,182)))

    def test_delta_identity(self):
        for m in range(183, 208):
            expected = ah.C(m,183)-ah.C(m,182)-sum(ah.C(m,r) for r in range(2,182))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(183,546)))
        self.assertGreater(ah.delta(546),0)
        self.assertEqual(min(m for m in range(183,750) if ah.delta(m)>0),546)

    def test_exact_normalized_monotonicity(self):
        for m in range(546,559):
            self.assertGreater(ah.delta(m+1)*ah.C(m,182),ah.delta(m)*ah.C(m+1,182))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(546), 230344386280611629735365055685058935855761352860812344238986137361823363754155426367822905590184084235760116877603714893028519656427864327566957163380809846236814336)
        with self.assertRaises(ValueError):
            ah.conditional_bound(545)


if __name__ == "__main__":
    unittest.main()
