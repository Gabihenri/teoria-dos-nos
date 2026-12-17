import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_92_32set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah792",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH792Tests(unittest.TestCase):
    def test_thirty_one_generator_star_exception(self):
        counts=[0]*31
        counts[0]=31
        self.assertEqual(ah.generated_32sets_upper_bound(*counts),2**31-32)

    def test_direct_thirty_two_set_generator(self):
        counts=[0]*30+[1]
        self.assertEqual(ah.generated_32sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],32)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_32"],rows[0]["target_D32"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(32,92)-ah.deficit(31,92),-49759201395203989591049)
        self.assertEqual(ah.deficit(32,93)-ah.deficit(31,93),179870937963612175177512)
        for m in range(93,104):
            self.assertGreaterEqual(ah.deficit(32,m),ah.deficit(31,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(90,96)],
          [1237878523283892315278722043,2475581073454072839820869117,
           4951013769120593039752626975,9901977779039790875515665569,
           19804135429017545363206511347,39608909989251771970917740053])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(92)

if __name__=="__main__":
    unittest.main()
