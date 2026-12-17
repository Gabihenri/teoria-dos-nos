import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_242_182set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7242", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7242Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(182, 182), 1 - sum((181-r)*ah.C(182,r) for r in range(2,181)))
        self.assertEqual(ah.deficit(182, 181), -sum((181-r)*ah.C(181,r) for r in range(2,181)))

    def test_delta_identity(self):
        for m in range(182, 207):
            expected = ah.C(m,182)-ah.C(m,181)-sum(ah.C(m,r) for r in range(2,181))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(182,543)))
        self.assertGreater(ah.delta(543),0)
        self.assertEqual(min(m for m in range(182,740) if ah.delta(m)>0),543)

    def test_exact_normalized_monotonicity(self):
        for m in range(543,556):
            self.assertGreater(ah.delta(m+1)*ah.C(m,181),ah.delta(m)*ah.C(m+1,181))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(543), 28793048285076453107576072600165321483264690965009391128987864764554411344440640830356393659673978181897999110952459282506709216183378677062626772112988184779091167)
        with self.assertRaises(ValueError):
            ah.conditional_bound(542)


if __name__ == "__main__":
    unittest.main()
