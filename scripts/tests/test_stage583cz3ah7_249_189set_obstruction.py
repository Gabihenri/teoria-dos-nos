import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_249_189set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7249", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7249Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(189, 189), 1 - sum((188-r)*ah.C(189,r) for r in range(2,188)))
        self.assertEqual(ah.deficit(189, 188), -sum((188-r)*ah.C(188,r) for r in range(2,188)))

    def test_delta_identity(self):
        for m in range(189, 214):
            expected = ah.C(m,189)-ah.C(m,188)-sum(ah.C(m,r) for r in range(2,188))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(189,564)))
        self.assertGreater(ah.delta(564),0)
        self.assertEqual(min(m for m in range(189,950) if ah.delta(m)>0),564)

    def test_exact_normalized_monotonicity(self):
        for m in range(564,577):
            self.assertGreater(ah.delta(m+1)*ah.C(m,188),ah.delta(m)*ah.C(m+1,188))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(564), 60383398797144659371882460716613647931732275017172474787007069444627635710962155200137781636256780080667666127889186172220429622138773835434276309286330200641357975634760)
        with self.assertRaises(ValueError):
            ah.conditional_bound(563)

if __name__ == "__main__":
    unittest.main()
