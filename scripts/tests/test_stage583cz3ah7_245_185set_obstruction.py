import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_245_185set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7245", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7245Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(185, 185), 1 - sum((184-r)*ah.C(185,r) for r in range(2,184)))
        self.assertEqual(ah.deficit(185, 184), -sum((184-r)*ah.C(184,r) for r in range(2,184)))

    def test_delta_identity(self):
        for m in range(185, 210):
            expected = ah.C(m,185)-ah.C(m,184)-sum(ah.C(m,r) for r in range(2,184))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(185,552)))
        self.assertGreater(ah.delta(552),0)
        self.assertEqual(min(m for m in range(185,780) if ah.delta(m)>0),552)

    def test_exact_normalized_monotonicity(self):
        for m in range(552,565):
            self.assertGreater(ah.delta(m+1)*ah.C(m,184),ah.delta(m)*ah.C(m+1,184))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(552), 14742040721959144782773214178854513534453864389801593125243048267924638335896068327142402601457183234321025755398340149947579363100537477077109725205030539784074475696)
        with self.assertRaises(ValueError):
            ah.conditional_bound(551)


if __name__ == "__main__":
    unittest.main()
