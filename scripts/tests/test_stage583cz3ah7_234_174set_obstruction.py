import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_234_174set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7234", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7234Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(174, 174), 1 - sum((173-r)*ah.C(174,r) for r in range(2,173)))
        self.assertEqual(ah.deficit(174, 173), -sum((173-r)*ah.C(173,r) for r in range(2,173)))

    def test_delta_identity(self):
        for m in range(174, 199):
            expected = ah.C(m,174)-ah.C(m,173)-sum(ah.C(m,r) for r in range(2,173))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(174,519)))
        self.assertGreater(ah.delta(519),0)
        self.assertEqual(min(m for m in range(174,600) if ah.delta(m)>0),519)

    def test_exact_normalized_monotonicity(self):
        for m in range(519,532):
            self.assertGreater(ah.delta(m+1)*ah.C(m,173),ah.delta(m)*ah.C(m+1,173))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(519),1716199415032651502884894811613145368538064659717557544079100143290052642366251190256943269492344658555373715011669924947461269078913456533462836403050741727)
        with self.assertRaises(ValueError):
            ah.conditional_bound(518)


if __name__ == "__main__":
    unittest.main()
