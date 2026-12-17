import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_252_192set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7252", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7252Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(192, 192), 1 - sum((191-r)*ah.C(192,r) for r in range(2,191)))
        self.assertEqual(ah.deficit(192, 191), -sum((191-r)*ah.C(191,r) for r in range(2,191)))

    def test_delta_identity(self):
        for m in range(192, 217):
            expected = ah.C(m,192)-ah.C(m,191)-sum(ah.C(m,r) for r in range(2,191))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(192,573)))
        self.assertGreater(ah.delta(573),0)
        self.assertEqual(min(m for m in range(192,1000) if ah.delta(m)>0),573)

    def test_exact_normalized_monotonicity(self):
        for m in range(573,586):
            self.assertGreater(ah.delta(m+1)*ah.C(m,191),ah.delta(m)*ah.C(m+1,191))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(573), 30916300184138066076783560466479465319447774765108371875107013387751302301599872841691946986627893201832703976812577705443442722637227140378315976805175735837639778564483619)
        with self.assertRaises(ValueError):
            ah.conditional_bound(572)

if __name__ == "__main__":
    unittest.main()
