import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_247_187set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7247", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7247Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(187, 187), 1 - sum((186-r)*ah.C(187,r) for r in range(2,186)))
        self.assertEqual(ah.deficit(187, 186), -sum((186-r)*ah.C(186,r) for r in range(2,186)))

    def test_delta_identity(self):
        for m in range(187, 212):
            expected = ah.C(m,187)-ah.C(m,186)-sum(ah.C(m,r) for r in range(2,186))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(187,558)))
        self.assertGreater(ah.delta(558),0)
        self.assertEqual(min(m for m in range(187,850) if ah.delta(m)>0),558)

    def test_exact_normalized_monotonicity(self):
        for m in range(558,571):
            self.assertGreater(ah.delta(m+1)*ah.C(m,186),ah.delta(m)*ah.C(m+1,186))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(558), 943490606205385287609714661094102376272507619736269031475727248998784424010350849735032990912410876119179007327844667976394353986311111297069579622394041349401237582728)
        with self.assertRaises(ValueError):
            ah.conditional_bound(557)

if __name__ == "__main__":
    unittest.main()
