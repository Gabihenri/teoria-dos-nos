import importlib.util
import math
import pathlib
import unittest

P = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_66_sextuple_obstruction.py"
S = importlib.util.spec_from_file_location("ah766", P)
ah = importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH766(unittest.TestCase):
    def test_six_set_generator_count(self):
        self.assertEqual(ah.generated_6sets_upper_bound(5, 0, 0, 0), 26)
        self.assertEqual(ah.generated_6sets_upper_bound(4, 2, 1, 1),
                         math.comb(8, 2)+math.comb(8, 3)+math.comb(8, 4)+math.comb(4, 5))

    def test_missing_level_inequality_parameter_grid(self):
        for m in range(6, 15):
            for q in range(m+1):
                for t in range(m-q+1):
                    for u in range(m-q-t+1):
                        for v in range(m-q-t-u+1):
                            for w in range(m-q-t-u-v+1):
                                self.assertGreaterEqual(
                                    ah.missing_levels_lower_bound(m,q,t,u,v,w),
                                    ah.no_singleton_deficit(m))

    def test_improves_quintuple_bound_from_fifteen(self):
        for m in range(15, 61):
            self.assertGreaterEqual(
                ah.no_singleton_deficit(m),
                math.comb(m,5)-math.comb(m,3)-2*math.comb(m,2))

    def test_universal_values(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(15, 21)],
                         [30353,60828,122844,248731,503483,1017511])

    def test_parameter_audit(self):
        self.assertEqual(len(ah.audit_parameters(16)), 11)

if __name__ == "__main__":
    unittest.main()
