import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_238_178set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7238", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7238Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(178, 178), 1 - sum((177-r)*ah.C(178,r) for r in range(2,177)))
        self.assertEqual(ah.deficit(178, 177), -sum((177-r)*ah.C(177,r) for r in range(2,177)))

    def test_delta_identity(self):
        for m in range(178, 203):
            expected = ah.C(m,178)-ah.C(m,177)-sum(ah.C(m,r) for r in range(2,177))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(178,531)))
        self.assertGreater(ah.delta(531),0)
        self.assertEqual(min(m for m in range(178,660) if ah.delta(m)>0),531)

    def test_exact_normalized_monotonicity(self):
        for m in range(531,544):
            self.assertGreater(ah.delta(m+1)*ah.C(m,177),ah.delta(m)*ah.C(m+1,177))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(531), 7029552803973742487342346801644969397744011848184188298832744565427115857888687074269190255276558036573086213670713435588437566957806218171134177553769216597215)
        with self.assertRaises(ValueError):
            ah.conditional_bound(530)


if __name__ == "__main__":
    unittest.main()
