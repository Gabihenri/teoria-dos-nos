import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_68_octuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah768",P)
ah=importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH768(unittest.TestCase):
    def test_octuple_minimal_subfamily_bound(self):
        self.assertEqual(ah.generated_8sets_upper_bound(7,0,0,0,0,0),120)
        self.assertEqual(ah.generated_8sets_upper_bound(4,2,1,1,1,1),
                         sum(math.comb(10,k) for k in range(2,7))+math.comb(4,7))

    def test_parameter_grid(self):
        for m in range(8,12):
            for q in range(m+1):
                for t in range(m-q+1):
                    for u in range(m-q-t+1):
                        for v in range(m-q-t-u+1):
                            for w in range(m-q-t-u-v+1):
                                for x in range(m-q-t-u-v-w+1):
                                    for y in range(m-q-t-u-v-w-x+1):
                                        self.assertGreaterEqual(
                                            ah.missing_levels_lower_bound(m,q,t,u,v,w,x,y),
                                            ah.no_singleton_deficit(m))

    def test_improvement_threshold(self):
        for m in range(21,81):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(21,26)],
                         [2012949,4031075,8101453,16302703,32804867])

    def test_audit(self):
        self.assertEqual(len(ah.audit_parameters(21)),14)

if __name__=="__main__":
    unittest.main()
