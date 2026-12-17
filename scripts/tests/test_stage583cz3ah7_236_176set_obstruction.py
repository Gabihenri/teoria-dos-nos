import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_236_176set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7236", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7236Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(176, 176), 1 - sum((175-r)*ah.C(176,r) for r in range(2,175)))
        self.assertEqual(ah.deficit(176, 175), -sum((175-r)*ah.C(175,r) for r in range(2,175)))

    def test_delta_identity(self):
        for m in range(176, 201):
            expected = ah.C(m,176)-ah.C(m,175)-sum(ah.C(m,r) for r in range(2,175))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(176,525)))
        self.assertGreater(ah.delta(525),0)
        self.assertEqual(min(m for m in range(176,600) if ah.delta(m)>0),525)

    def test_exact_normalized_monotonicity(self):
        for m in range(525,538):
            self.assertGreater(ah.delta(m+1)*ah.C(m,175),ah.delta(m)*ah.C(m+1,175))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(525), 109836762562089713936234685909742557402019742654460474201903376864646415815463044265935634362292730966448510348087644998305690141533312095280725530788309802907)
        with self.assertRaises(ValueError):
            ah.conditional_bound(524)


if __name__ == "__main__":
    unittest.main()
