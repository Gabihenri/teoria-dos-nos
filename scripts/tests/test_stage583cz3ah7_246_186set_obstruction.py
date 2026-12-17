import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_246_186set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7246", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7246Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(186, 186), 1 - sum((185-r)*ah.C(186,r) for r in range(2,185)))
        self.assertEqual(ah.deficit(186, 185), -sum((185-r)*ah.C(185,r) for r in range(2,185)))

    def test_delta_identity(self):
        for m in range(186, 211):
            expected = ah.C(m,186)-ah.C(m,185)-sum(ah.C(m,r) for r in range(2,185))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(186,555)))
        self.assertGreater(ah.delta(555),0)
        self.assertEqual(min(m for m in range(186,800) if ah.delta(m)>0),555)

    def test_exact_normalized_monotonicity(self):
        for m in range(555,568):
            self.assertGreater(ah.delta(m+1)*ah.C(m,185),ah.delta(m)*ah.C(m+1,185))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(555), 117936325775673159725913430321250216457865042724354034006208589670945803439441090188635050743700588844396704905939446315659179177878142626914529714575847973395022149663)
        with self.assertRaises(ValueError):
            ah.conditional_bound(554)


if __name__ == "__main__":
    unittest.main()
