import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_250_190set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7250", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7250Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(190, 190), 1 - sum((189-r)*ah.C(190,r) for r in range(2,189)))
        self.assertEqual(ah.deficit(190, 189), -sum((189-r)*ah.C(189,r) for r in range(2,189)))

    def test_delta_identity(self):
        for m in range(190, 215):
            expected = ah.C(m,190)-ah.C(m,189)-sum(ah.C(m,r) for r in range(2,189))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(190,567)))
        self.assertGreater(ah.delta(567),0)
        self.assertEqual(min(m for m in range(190,960) if ah.delta(m)>0),567)

    def test_exact_normalized_monotonicity(self):
        for m in range(567,580):
            self.assertGreater(ah.delta(m+1)*ah.C(m,189),ah.delta(m)*ah.C(m+1,189))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(567), 483067190377157277919870186904198764477894444947475879562309586375910660114291688009999796898477354149332274978443148310266736465183749856443980105056386640432448593656671)
        with self.assertRaises(ValueError):
            ah.conditional_bound(566)

if __name__ == "__main__":
    unittest.main()
