import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_237_177set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7237", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)


class AH7237Tests(unittest.TestCase):
    def test_deficit_boundary_values(self):
        self.assertEqual(ah.deficit(177, 177), 1 - sum((176-r)*ah.C(177,r) for r in range(2,176)))
        self.assertEqual(ah.deficit(177, 176), -sum((176-r)*ah.C(176,r) for r in range(2,176)))

    def test_delta_identity(self):
        for m in range(177, 202):
            expected = ah.C(m,177)-ah.C(m,176)-sum(ah.C(m,r) for r in range(2,176))
            self.assertEqual(ah.delta(m), expected)

    def test_exhaustive_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in range(177,528)))
        self.assertGreater(ah.delta(528),0)
        self.assertEqual(min(m for m in range(177,650) if ah.delta(m)>0),528)

    def test_exact_normalized_monotonicity(self):
        for m in range(528,541):
            self.assertGreater(ah.delta(m+1)*ah.C(m,176),ah.delta(m)*ah.C(m+1,176))

    def test_conditional_bound(self):
        self.assertEqual(ah.conditional_bound(528), 878694100496717765621511231157061196807442991556098060297209354270719977776156145043259042353194393068432408357815451863464763974565006185472997876477510480480)
        with self.assertRaises(ValueError):
            ah.conditional_bound(527)


if __name__ == "__main__":
    unittest.main()
