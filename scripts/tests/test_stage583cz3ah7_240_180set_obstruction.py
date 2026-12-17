import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_240_180set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7240", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7240Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(180, 180), 1 - sum((179-r)*ah.C(180,r) for r in range(2,179)))
        self.assertEqual(ah.deficit(180, 179), -sum((179-r)*ah.C(179,r) for r in range(2,179)))

    def test_delta_identity(self):
        for m in range(180, 205):
            expected = ah.C(m,180)-ah.C(m,179)-sum(ah.C(m,r) for r in range(2,179))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(180,537)))
        self.assertGreater(ah.delta(537),0)
        self.assertEqual(min(m for m in range(180,700) if ah.delta(m)>0),537)

    def test_exact_normalized_monotonicity(self):
        for m in range(537,550):
            self.assertGreater(ah.delta(m+1)*ah.C(m,179),ah.delta(m)*ah.C(m+1,179))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(537), 449891379454319554838221717881020329475912136314916045373406304943319378210487183629176515617247641720335756364403729028728707036161815108069920171785344250015387)
        with self.assertRaises(ValueError):
            ah.conditional_bound(536)


if __name__ == "__main__":
    unittest.main()
