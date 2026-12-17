import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_117_57set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7117",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7117Tests(unittest.TestCase):
    def test_fifty_six_generator_star_exception(self):
        counts=[0]*56
        counts[0]=56
        self.assertEqual(ah.generated_57sets_upper_bound(*counts),
                         sum(ah.C(56,r) for r in range(2,56))+1)

    def test_direct_fifty_seventh_set_generator(self):
        counts=[0]*55+[1]
        self.assertEqual(ah.generated_57sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_57"],rows[0]["target_D57"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(57,167)-ah.deficit(56,167),
                         -7171370496101462975269015232868695468591096)
        self.assertEqual(ah.deficit(57,168)-ah.deficit(56,168),
                         48792831720057954813185973345503419977896601)
        for m in range(168,179):
            self.assertGreaterEqual(ah.deficit(57,m),ah.deficit(56,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(168,173)],
          [374144017559963365378216702110515412384972489881776,
           748288083912758450814388217407004170273364957669225,
           1496576328546753054005566824909958842794380786219570,
           2993153025747977476358027921469148973711041387857379,
           5986306788804897689409844386236760523666642406541940])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(167)

if __name__=="__main__":
    unittest.main()
