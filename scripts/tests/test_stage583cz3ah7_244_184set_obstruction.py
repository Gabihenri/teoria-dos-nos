import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_244_184set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7244", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7244Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(184, 184), 1 - sum((183-r)*ah.C(184,r) for r in range(2,183)))
        self.assertEqual(ah.deficit(184, 183), -sum((183-r)*ah.C(183,r) for r in range(2,183)))

    def test_delta_identity(self):
        for m in range(184, 209):
            expected = ah.C(m,184)-ah.C(m,183)-sum(ah.C(m,r) for r in range(2,183))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(184,549)))
        self.assertGreater(ah.delta(549),0)
        self.assertEqual(min(m for m in range(184,760) if ah.delta(m)>0),549)

    def test_exact_normalized_monotonicity(self):
        for m in range(549,562):
            self.assertGreater(ah.delta(m+1)*ah.C(m,183),ah.delta(m)*ah.C(m+1,183))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(549), 1842755090244893070524426835426831795074240942820663041771751569700310616363466868365534352146349496909046279381646490204010045173779020860444913843962607133843648571)
        with self.assertRaises(ValueError):
            ah.conditional_bound(548)


if __name__ == "__main__":
    unittest.main()
