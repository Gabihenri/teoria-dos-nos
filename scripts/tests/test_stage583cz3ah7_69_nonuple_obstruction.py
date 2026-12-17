import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_69_nonuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah769",P)
ah=importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH769(unittest.TestCase):
    def test_ninth_level_star_exception(self):
        self.assertEqual(ah.generated_9sets_upper_bound(8,0,0,0,0,0,0),
                         sum(math.comb(8,j) for j in range(2,8))+1)

    def test_parameter_grid(self):
        for m in range(9,12):
            for q in range(m+1):
                for t in range(m-q+1):
                    for u in range(m-q-t+1):
                        for v in range(m-q-t-u+1):
                            for w in range(m-q-t-u-v+1):
                                for x in range(m-q-t-u-v-w+1):
                                    for y in range(m-q-t-u-v-w-x+1):
                                        for z in range(m-q-t-u-v-w-x-y+1):
                                            self.assertGreaterEqual(
                                                ah.missing_levels_lower_bound(m,q,t,u,v,w,x,y,z),
                                                ah.no_singleton_deficit(m))

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(23)-ah.previous_deficit(23),-63756)
        self.assertEqual(ah.no_singleton_deficit(24)-ah.previous_deficit(24),35903)
        for m in range(24,81):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(24,29)],
                         [16266800,32569647,65374664,131340074,263861464])

    def test_audit(self):
        self.assertEqual(len(ah.audit_parameters(16)),8)

if __name__=="__main__":
    unittest.main()
