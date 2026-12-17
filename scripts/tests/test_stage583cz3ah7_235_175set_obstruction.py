import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_235_175set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7235", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7235Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(175, 175), 1 - sum((174-r)*ah.C(175,r) for r in range(2,174)))
        self.assertEqual(ah.deficit(175, 174), -sum((174-r)*ah.C(174,r) for r in range(2,174)))

    def test_delta_identity(self):
        for m in range(175, 200):
            expected = ah.C(m,175)-ah.C(m,174)-sum(ah.C(m,r) for r in range(2,174))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(175,522)))
        self.assertGreater(ah.delta(522),0)
        self.assertEqual(min(m for m in range(175,600) if ah.delta(m)>0),522)

    def test_exact_normalized_monotonicity(self):
        for m in range(522,535):
            self.assertGreater(ah.delta(m+1)*ah.C(m,174),ah.delta(m)*ah.C(m+1,174))

    def test_conditional_bound(self):
        self.assertEqual(
            ah.conditional_bound(522),
            13729595320261213231195426632158791364612377651442245397043275490148420003019448282916382185397548609369100410869750223975404226965919698929606252186803406224,
        )
        with self.assertRaises(ValueError):
            ah.conditional_bound(521)


if __name__ == "__main__":
    unittest.main()
