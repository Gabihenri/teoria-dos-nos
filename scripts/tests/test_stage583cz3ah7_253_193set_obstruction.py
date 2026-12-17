import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_253_193set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7253", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7253Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(193, 193), 1 - sum((192-r)*ah.C(193,r) for r in range(2,192)))
        self.assertEqual(ah.deficit(193, 192), -sum((192-r)*ah.C(192,r) for r in range(2,192)))

    def test_delta_identity(self):
        for m in range(193, 218):
            expected = ah.C(m,193)-ah.C(m,192)-sum(ah.C(m,r) for r in range(2,192))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(193,576)))
        self.assertGreater(ah.delta(576),0)
        self.assertEqual(min(m for m in range(193,1020) if ah.delta(m)>0),576)

    def test_exact_normalized_monotonicity(self):
        for m in range(576,589):
            self.assertGreater(ah.delta(m+1)*ah.C(m,192),ah.delta(m)*ah.C(m+1,192))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(576), 247330401473104529499259836826272880693332894353742422581483579212322986337508503359206457642685452959070978612926037034658134320072141128236704620344267489652745984161140096)
        with self.assertRaises(ValueError):
            ah.conditional_bound(575)

if __name__ == "__main__":
    unittest.main()
