import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_98_38set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah798",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH798Tests(unittest.TestCase):
    def test_thirty_seven_generator_star_exception(self):
        counts=[0]*37
        counts[0]=37
        self.assertEqual(ah.generated_38sets_upper_bound(*counts),2**37-38)

    def test_direct_thirty_eight_set_generator(self):
        counts=[0]*36+[1]
        self.assertEqual(ah.generated_38sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],38)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_38"],rows[0]["target_D38"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(38,110)-ah.deficit(37,110),-3191598886972874064302305139)
        self.assertEqual(ah.deficit(38,111)-ah.deficit(37,111),13996591487245877721545430087)
        for m in range(111,124):
            self.assertGreaterEqual(ah.deficit(38,m),ah.deficit(37,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(111,116)],
          [2596030340108595817924868979311765,
           5192074676808678881727459504057502,
           10384197726589593446836212249019462,
           20768507416032973283515645758540731,
           41537238757773519346717734038081043])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(110)

if __name__=="__main__":
    unittest.main()
