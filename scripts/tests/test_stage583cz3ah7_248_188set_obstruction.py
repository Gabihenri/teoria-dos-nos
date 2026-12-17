import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_248_188set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7248", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7248Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(188, 188), 1 - sum((187-r)*ah.C(188,r) for r in range(2,187)))
        self.assertEqual(ah.deficit(188, 187), -sum((187-r)*ah.C(187,r) for r in range(2,187)))

    def test_delta_identity(self):
        for m in range(188, 213):
            expected = ah.C(m,188)-ah.C(m,187)-sum(ah.C(m,r) for r in range(2,187))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(188,561)))
        self.assertGreater(ah.delta(561),0)
        self.assertEqual(min(m for m in range(188,900) if ah.delta(m)>0),561)

    def test_exact_normalized_monotonicity(self):
        for m in range(561,574):
            self.assertGreater(ah.delta(m+1)*ah.C(m,187),ah.delta(m)*ah.C(m+1,187))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(561), 7547924849643082366525972698615068136815106888730878429604174414015499450578241420705122856300080772134667721383419362695744199974961607064971441785584307848721402255819)
        with self.assertRaises(ValueError):
            ah.conditional_bound(560)

if __name__ == "__main__":
    unittest.main()
