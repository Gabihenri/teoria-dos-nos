import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_77_septendecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah777",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH777Tests(unittest.TestCase):
    def test_seventeen_set_star_exception(self):
        expected=sum(math.comb(16,k) for k in range(2,16))+1
        self.assertEqual(ah.generated_17sets_upper_bound(16,*([0]*15)),expected)

    def test_direct_seventeen_set_generator(self):
        self.assertEqual(ah.generated_17sets_upper_bound(*([0]*15+[1])),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],17)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_17"],rows[0]["target_D17"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(47)-ah.previous_deficit(47),-72579728004)
        self.assertEqual(ah.no_singleton_deficit(48)-ah.previous_deficit(48),120116886727)
        for m in range(48,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(48,53)],
          [280313701061088,560747519009575,1122000548136024,2244479997644288,4488816461074808])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(47)

if __name__=="__main__":
    unittest.main()
