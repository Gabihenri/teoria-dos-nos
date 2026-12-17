import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_97_37set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah797",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH797Tests(unittest.TestCase):
    def test_thirty_six_generator_star_exception(self):
        counts=[0]*36
        counts[0]=36
        self.assertEqual(ah.generated_37sets_upper_bound(*counts),2**36-37)

    def test_direct_thirty_seven_set_generator(self):
        counts=[0]*35+[1]
        self.assertEqual(ah.generated_37sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],37)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_37"],rows[0]["target_D37"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(37,107)-ah.deficit(36,107),-502350237301063573235240992)
        self.assertEqual(ah.deficit(37,108)-ah.deficit(36,108),2138670968853284035532087399)
        for m in range(108,121):
            self.assertGreaterEqual(ah.deficit(37,m),ah.deficit(36,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(108,113)],
          [324500469049883888494519551892840,
           649003076770736630273074635876751,
           1298013574254854422525402338501388,
           2596044336700083063802590524741852,
           5192123049780914565108752744958040])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(107)

if __name__=="__main__":
    unittest.main()
