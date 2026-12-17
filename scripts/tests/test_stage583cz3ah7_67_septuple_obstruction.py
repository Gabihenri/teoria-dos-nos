import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_67_septuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah767",P)
ah=importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH767(unittest.TestCase):
    def test_septuple_minimal_subfamily_bound(self):
        # Six pair generators around one common point: one star family.
        self.assertEqual(ah.generated_7sets_upper_bound(6,0,0,0,0), 57)
        self.assertEqual(ah.generated_7sets_upper_bound(4,2,1,1,1),
                         sum(math.comb(9,k) for k in range(2,6))+math.comb(4,6))

    def test_parameter_grid(self):
        for m in range(7,13):
            for q in range(m+1):
                for t in range(m-q+1):
                    for u in range(m-q-t+1):
                        for v in range(m-q-t-u+1):
                            for w in range(m-q-t-u-v+1):
                                for x in range(m-q-t-u-v-w+1):
                                    self.assertGreaterEqual(
                                        ah.missing_levels_lower_bound(m,q,t,u,v,w,x),
                                        ah.no_singleton_deficit(m))

    def test_improvement_threshold(self):
        for m in range(18,81):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(18,23)],
                         [248068,496871,1000430,2018021,4070268])

    def test_audit(self):
        self.assertEqual(len(ah.audit_parameters(18)),12)

if __name__=="__main__":
    unittest.main()
