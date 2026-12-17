import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_79_nonodecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah779",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH779Tests(unittest.TestCase):
    def test_nineteen_set_star_exception(self):
        expected=sum(math.comb(18,k) for k in range(2,18))+1
        self.assertEqual(ah.generated_19sets_upper_bound(18,*([0]*17)),expected)

    def test_direct_nineteen_set_generator(self):
        self.assertEqual(ah.generated_19sets_upper_bound(*([0]*17+[1])),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],19)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_19"],rows[0]["target_D19"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(53)-ah.previous_deficit(53),-2602291417604)
        self.assertEqual(ah.no_singleton_deficit(54)-ah.previous_deficit(54),4998190699329)
        for m in range(54,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(54,59)],
          [17967557263963204,35940112718626601,71900424592187276,
           143848830636733706,287793624178184784])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(53)

if __name__=="__main__":
    unittest.main()
