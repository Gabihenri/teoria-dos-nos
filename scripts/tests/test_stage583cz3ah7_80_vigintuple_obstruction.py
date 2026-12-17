import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_80_vigintuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah780",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH780Tests(unittest.TestCase):
    def test_twenty_set_star_exception(self):
        expected=sum(math.comb(19,k) for k in range(2,19))+1
        self.assertEqual(ah.generated_20sets_upper_bound(19,*([0]*18)),expected)

    def test_direct_twenty_set_generator(self):
        self.assertEqual(ah.generated_20sets_upper_bound(*([0]*18+[1])),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],20)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_20"],rows[0]["target_D20"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(56)-ah.previous_deficit(56),-15716944573912)
        self.assertEqual(ah.no_singleton_deficit(57)-ah.previous_deficit(57),32264507784290)
        for m in range(57,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(57,62)],
          [143816566128949416,287665396765684091,575459020943869861,
           1151221862187383923,2303051364974055203])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(56)

if __name__=="__main__":
    unittest.main()
