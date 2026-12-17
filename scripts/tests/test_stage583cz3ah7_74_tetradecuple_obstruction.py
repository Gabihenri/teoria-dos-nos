import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_74_tetradecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah774",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH774Tests(unittest.TestCase):
    def test_fourteen_set_star_exception(self):
        expected=sum(math.comb(13,j) for j in range(2,13))+1
        self.assertEqual(ah.generated_14sets_upper_bound(13,0,0,0,0,0,0,0,0,0,0,0,0),expected)
        self.assertEqual(ah.generated_14sets_upper_bound(0,0,0,0,0,0,0,0,0,0,0,0,1),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],14)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_14"],rows[0]["target_D14"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(38)-ah.previous_deficit(38),-356808353)
        self.assertEqual(ah.no_singleton_deficit(39)-ah.previous_deficit(39),446729748)
        for m in range(39,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(39,44)],
          [545117304311,1090681338799,2183416483987,4371800096203,8753534448383])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(38)

if __name__=="__main__":
    unittest.main()
