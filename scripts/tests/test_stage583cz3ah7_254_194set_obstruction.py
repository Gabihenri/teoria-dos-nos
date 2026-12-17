import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_254_194set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7254", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7254Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(194, 194), 1 - sum((193-r)*ah.C(194,r) for r in range(2,193)))
        self.assertEqual(ah.deficit(194, 193), -sum((193-r)*ah.C(193,r) for r in range(2,193)))

    def test_delta_identity(self):
        for m in range(194, 219):
            expected = ah.C(m,194)-ah.C(m,193)-sum(ah.C(m,r) for r in range(2,193))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(194,579)))
        self.assertGreater(ah.delta(579),0)
        self.assertEqual(min(m for m in range(194,1030) if ah.delta(m)>0),579)

    def test_exact_normalized_monotonicity(self):
        for m in range(579,592):
            self.assertGreater(ah.delta(m+1)*ah.C(m,193),ah.delta(m)*ah.C(m+1,193))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(579), 1978643211784836241922426245027389202661446374039369186483234120179998724430368265167615267410390401862885672563038667832732464448748806735616428029759978719947804639148993703)
        with self.assertRaises(ValueError):
            ah.conditional_bound(578)

if __name__ == "__main__":
    unittest.main()
