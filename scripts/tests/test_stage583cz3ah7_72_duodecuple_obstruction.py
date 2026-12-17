import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_72_duodecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah772",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH772Tests(unittest.TestCase):
    def test_twelve_set_star_exception(self):
        expected=sum(math.comb(11,j) for j in range(2,11))+1
        self.assertEqual(ah.generated_12sets_upper_bound(11,0,0,0,0,0,0,0,0,0,0),expected)

    def test_parameter_grid_through_m12(self):
        rows=ah.audit_parameters(12)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["parameter_vectors"],math.comb(23,11))
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_12"],rows[0]["target_D12"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(32)-ah.previous_deficit(32),-10825820)
        self.assertEqual(ah.no_singleton_deficit(33)-ah.previous_deficit(33),10604448)
        for m in range(33,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(33,38)],
                         [8470849868,16952304481,33958074251,68046920229,136355383571])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(32)

if __name__=="__main__":
    unittest.main()
