import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_233_173set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7233", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7233Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(
            ah.deficit(173, 173),
            1 - sum((172-r) * ah.C(173, r) for r in range(2, 172)),
        )
        self.assertEqual(
            ah.deficit(173, 172),
            -sum((172-r) * ah.C(172, r) for r in range(2, 172)),
        )

    def test_delta_identity(self):
        for m in range(173, 198):
            expected = ah.C(m, 173) - ah.C(m, 172) - sum(
                ah.C(m, r) for r in range(2, 172)
            )
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(173, 516)))
        self.assertGreater(ah.delta(516), 0)
        self.assertEqual(min(m for m in range(173, 600) if ah.delta(m) > 0), 516)

    def test_exact_normalized_monotonicity(self):
        for m in range(516, 529):
            self.assertGreater(
                ah.delta(m + 1) * ah.C(m, 172),
                ah.delta(m) * ah.C(m + 1, 172),
            )

    def test_conditional_bound(self):
        self.assertEqual(
            ah.conditional_bound(516),
            214524926879081415298580083513409335818086621759561724724738504666751993547781873946234282757023936640879524332036263162912427605082079182572775299743284168,
        )
        with self.assertRaises(ValueError):
            ah.conditional_bound(515)


if __name__ == "__main__":
    unittest.main()
