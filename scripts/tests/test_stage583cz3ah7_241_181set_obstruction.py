import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_241_181set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7241", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7241Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(181, 181), 1 - sum((180-r)*ah.C(181,r) for r in range(2,180)))
        self.assertEqual(ah.deficit(181, 180), -sum((180-r)*ah.C(180,r) for r in range(2,180)))

    def test_delta_identity(self):
        for m in range(181, 206):
            expected = ah.C(m,181)-ah.C(m,180)-sum(ah.C(m,r) for r in range(2,180))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(181,540)))
        self.assertGreater(ah.delta(540),0)
        self.assertEqual(min(m for m in range(181,720) if ah.delta(m)>0),540)

    def test_exact_normalized_monotonicity(self):
        for m in range(540,553):
            self.assertGreater(ah.delta(m+1)*ah.C(m,180),ah.delta(m)*ah.C(m+1,180))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(540), 3599131035634556547442175792461439799064675564521558226014036850180202755672470288298663418452326799667427889988484458473581033743707364081650834340737381587927736)
        with self.assertRaises(ValueError):
            ah.conditional_bound(539)


if __name__ == "__main__":
    unittest.main()
