import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_255_195set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7255", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7255Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(
            ah.deficit(195, 195),
            1 - sum((194-r)*ah.C(195, r) for r in range(2, 194))
        )
        self.assertEqual(
            ah.deficit(195, 194),
            -sum((194-r)*ah.C(194, r) for r in range(2, 194))
        )

    def test_delta_identity(self):
        for m in range(195, 220):
            expected = ah.C(m, 195)-ah.C(m, 194)-sum(ah.C(m, r) for r in range(2, 194))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m) < 0 for m in range(195, 582)))
        self.assertGreater(ah.delta(582), 0)
        self.assertEqual(min(m for m in range(195, 1100) if ah.delta(m) > 0), 582)

    def test_exact_normalized_monotonicity(self):
        for m in range(582, 595):
            self.assertGreater(ah.delta(m+1)*ah.C(m, 194), ah.delta(m)*ah.C(m+1, 194))

    def test_conditional_bound(self):
        self.assertEqual(
            ah.conditional_bound(582),
            15829145694278689975093538090341149075483637682229727579853818773015039877808520875075489933272061887299384930045741378087593801045975318243082775751192712474037278106114867528
        )
        with self.assertRaises(ValueError):
            ah.conditional_bound(581)


if __name__ == "__main__":
    unittest.main()
