import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_71_undecuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah771",P)
ah=importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH771(unittest.TestCase):
    def test_eleventh_level_star_exception(self):
        self.assertEqual(ah.generated_11sets_upper_bound(10,0,0,0,0,0,0,0,0),
                         sum(math.comb(10,j) for j in range(2,10))+1)

    def test_parameter_grid(self):
        for m in (11,12):
            for total in range(m+1):
                for counts in ah.weak_compositions_bounded(total,10):
                    self.assertGreaterEqual(
                        ah.missing_levels_lower_bound(m,*counts),
                        ah.no_singleton_deficit(m))

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(29)-ah.previous_deficit(29),-1922236)
        self.assertEqual(ah.no_singleton_deficit(30)-ah.previous_deficit(30),1618229)
        for m in range(30,81):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(30,35)],
                         [1054518884,2110656237,4230011880,8481454316,17005769464])

    def test_audit(self):
        rows=ah.audit_parameters(11)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["parameter_vectors"],math.comb(21,10))

if __name__=="__main__":
    unittest.main()
