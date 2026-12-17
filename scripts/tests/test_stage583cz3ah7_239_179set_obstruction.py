import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_239_179set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7239", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7239Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(179, 179), 1 - sum((178-r)*ah.C(179,r) for r in range(2,178)))
        self.assertEqual(ah.deficit(179, 178), -sum((178-r)*ah.C(178,r) for r in range(2,178)))

    def test_delta_identity(self):
        for m in range(179, 204):
            expected = ah.C(m,179)-ah.C(m,178)-sum(ah.C(m,r) for r in range(2,178))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(179,534)))
        self.assertGreater(ah.delta(534),0)
        self.assertEqual(min(m for m in range(179,680) if ah.delta(m)>0),534)

    def test_exact_normalized_monotonicity(self):
        for m in range(534,547):
            self.assertGreater(ah.delta(m+1)*ah.C(m,178),ah.delta(m)*ah.C(m+1,178))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(534), 56236422431789942324643807539085632607116765543637098830188347871947398050270629094120336258949744495057124853096688606186885070706414834264329171588565355756888)
        with self.assertRaises(ValueError):
            ah.conditional_bound(533)


if __name__ == "__main__":
    unittest.main()
