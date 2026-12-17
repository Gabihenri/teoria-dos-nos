import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_88_28set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah788",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH788Tests(unittest.TestCase):
    def test_twenty_seven_generator_star_exception(self):
        counts=[0]*27
        counts[0]=27
        self.assertEqual(ah.generated_28sets_upper_bound(*counts),2**27-28)

    def test_direct_twenty_eight_set_generator(self):
        counts=[0]*26+[1]
        self.assertEqual(ah.generated_28sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],28)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_28"],rows[0]["target_D28"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(28,80)-ah.deficit(27,80),-32313605547572627099)
        self.assertEqual(ah.deficit(28,81)-ah.deficit(27,81),100107035154986960202)
        for m in range(81,101):
            self.assertGreaterEqual(ah.deficit(28,m),ah.deficit(27,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(81,86)],
          [2416979171879473888476359,4834058450794102763914945,
           9668481849904765633966743,19337816398335310669674061,
           38677338193722180142827139])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(80)

if __name__=="__main__":
    unittest.main()
