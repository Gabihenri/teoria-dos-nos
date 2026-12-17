import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_251_191set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7251", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7251Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(191, 191), 1 - sum((190-r)*ah.C(191,r) for r in range(2,190)))
        self.assertEqual(ah.deficit(191, 190), -sum((190-r)*ah.C(190,r) for r in range(2,190)))

    def test_delta_identity(self):
        for m in range(191, 216):
            expected = ah.C(m,191)-ah.C(m,190)-sum(ah.C(m,r) for r in range(2,190))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(191,570)))
        self.assertGreater(ah.delta(570),0)
        self.assertEqual(min(m for m in range(191,980) if ah.delta(m)>0),570)

    def test_exact_normalized_monotonicity(self):
        for m in range(570,583):
            self.assertGreater(ah.delta(m+1)*ah.C(m,190),ah.delta(m)*ah.C(m+1,190))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(570), 3864537523017258243083220663729853512817305189607076619717541760036958547345534121728104172281677050734259321259741753543594069874323973579517967320859056190001868967000944)
        with self.assertRaises(ValueError):
            ah.conditional_bound(569)

if __name__ == "__main__":
    unittest.main()
