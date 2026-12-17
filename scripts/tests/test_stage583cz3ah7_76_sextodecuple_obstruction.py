import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_76_sextodecuple_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah776",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH776Tests(unittest.TestCase):
    def test_sixteen_set_star_exception(self):
        expected=sum(math.comb(15,k) for k in range(2,15))+1
        self.assertEqual(ah.generated_16sets_upper_bound(15,*([0]*14)),expected)

    def test_direct_sixteen_set_generator(self):
        self.assertEqual(ah.generated_16sets_upper_bound(*([0]*14+[1])),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],16)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_16"],rows[0]["target_D16"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(44)-ah.previous_deficit(44),-12242203329)
        self.assertEqual(ah.no_singleton_deficit(45)-ah.previous_deficit(45),18624021496)
        for m in range(45,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(45,50)],
          [35000739037577,70020102097235,140120560666213,280433817947815,561253029125763])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(44)

if __name__=="__main__":
    unittest.main()
