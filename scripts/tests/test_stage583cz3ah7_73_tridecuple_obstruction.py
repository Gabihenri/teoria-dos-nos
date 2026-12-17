import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_73_tridecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah773",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH773Tests(unittest.TestCase):
    def test_thirteen_set_star_exception(self):
        expected=sum(math.comb(12,j) for j in range(2,12))+1
        self.assertEqual(ah.generated_13sets_upper_bound(12,0,0,0,0,0,0,0,0,0,0,0),expected)

    def test_parameter_grid_at_m13(self):
        rows=ah.audit_parameters(13)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["parameter_vectors"],math.comb(25,12))
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_13"],rows[0]["target_D13"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(35)-ah.previous_deficit(35),-61794388)
        self.assertEqual(ah.no_singleton_deficit(36)-ah.previous_deficit(36),68976989)
        for m in range(36,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(36,41)],
          [67977943240,136024863829,272380247770,545564034059,1092735144748])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(35)

if __name__=="__main__":
    unittest.main()
