import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_75_quindecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah775",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH775Tests(unittest.TestCase):
    def test_fifteen_set_star_exception(self):
        expected=sum(math.comb(14,k) for k in range(2,14))+1
        self.assertEqual(ah.generated_15sets_upper_bound(14,0,0,0,0,0,0,0,0,0,0,0,0),expected)

    def test_direct_fifteen_set_generator(self):
        self.assertEqual(ah.generated_15sets_upper_bound(0,0,0,0,0,0,0,0,0,0,0,0,1),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],15)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_15"],rows[0]["target_D15"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(41)-ah.previous_deficit(41),-2080902766)
        self.assertEqual(ah.no_singleton_deficit(42)-ah.previous_deficit(42),2886224971)
        for m in range(42,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(42,47)],
          [4368913871232,8740713967939,17494248416838,35019363059073,70100458568380])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(41)

if __name__=="__main__":
    unittest.main()
