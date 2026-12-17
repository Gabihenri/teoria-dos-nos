import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_78_octodecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah778",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH778Tests(unittest.TestCase):
    def test_eighteen_set_star_exception(self):
        expected=sum(math.comb(17,k) for k in range(2,17))+1
        self.assertEqual(ah.generated_18sets_upper_bound(17,*([0]*16)),expected)

    def test_direct_eighteen_set_generator(self):
        self.assertEqual(ah.generated_18sets_upper_bound(*([0]*16+[1])),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],18)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_18"],rows[0]["target_D18"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(50)-ah.previous_deficit(50),-433262078375)
        self.assertEqual(ah.no_singleton_deficit(51)-ah.previous_deficit(51),774705741725)
        for m in range(51,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(51,56)],
          [2244434358351173,4489643422444836,8982477486272376,17972555454662533,35960311873559795])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(50)

if __name__=="__main__":
    unittest.main()
