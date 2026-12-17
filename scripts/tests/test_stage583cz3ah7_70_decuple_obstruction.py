import importlib.util
import math
import pathlib
import unittest

P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_70_decuple_obstruction.py"
S=importlib.util.spec_from_file_location("ah770",P)
ah=importlib.util.module_from_spec(S)
S.loader.exec_module(ah)

class AH770(unittest.TestCase):
    def test_tenth_level_star_exception(self):
        self.assertEqual(ah.generated_10sets_upper_bound(9,0,0,0,0,0,0,0),
                         sum(math.comb(9,j) for j in range(2,9))+1)

    def test_parameter_grid(self):
        for m in (10,11):
            for total in range(m+1):
                for counts in ah.weak_compositions_bounded(total,9):
                    self.assertGreaterEqual(
                        ah.missing_levels_lower_bound(m,*counts),
                        ah.no_singleton_deficit(m))

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(26)-ah.previous_deficit(26),-346775)
        self.assertEqual(ah.no_singleton_deficit(27)-ah.previous_deficit(27),243789)
        for m in range(27,81):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(27,32)],
                         [131096285,262436548,526298208,1056137113,2119355395])

    def test_audit(self):
        rows=ah.audit_parameters(10)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["parameter_vectors"],math.comb(19,9))

if __name__=="__main__":
    unittest.main()
