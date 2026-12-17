import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_101_41set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7101",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7101Tests(unittest.TestCase):
    def test_forty_generator_star_exception(self):
        counts=[0]*40
        counts[0]=40
        self.assertEqual(ah.generated_41sets_upper_bound(*counts),2**40-41)

    def test_direct_forty_first_set_generator(self):
        counts=[0]*39+[1]
        self.assertEqual(ah.generated_41sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_41"],rows[0]["target_D41"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(41,119)-ah.deficit(40,119),-825529257212257401165395050444)
        self.assertEqual(ah.deficit(41,120)-ah.deficit(40,120),3937080424354273770503834625455)
        for m in range(120,131):
            self.assertGreaterEqual(ah.deficit(41,m),ah.deficit(40,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(120,125)],
          [1329194974614627382607760444478317296,
           2658393886309679119489291392791264607,
           5316801234919145726314696627876511064,
           10633633568294728107754814230400190418,
           21267329333502329525760470410094712696])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(119)

if __name__=="__main__":
    unittest.main()
