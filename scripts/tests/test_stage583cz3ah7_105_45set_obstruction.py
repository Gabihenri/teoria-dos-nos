import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_105_45set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7105",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7105Tests(unittest.TestCase):
    def test_forty_four_generator_star_exception(self):
        counts=[0]*44
        counts[0]=44
        self.assertEqual(ah.generated_45sets_upper_bound(*counts),2**44-45)

    def test_direct_forty_fifth_set_generator(self):
        counts=[0]*43+[1]
        self.assertEqual(ah.generated_45sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_45"],rows[0]["target_D45"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(45,131)-ah.deficit(44,131),-1384692086200241385688195050759652)
        self.assertEqual(ah.deficit(45,132)-ah.deficit(44,132),7310446663046687170972568172199765)
        for m in range(132,143):
            self.assertGreaterEqual(ah.deficit(45,m),ah.deficit(44,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(132,137)],
          [5444456944283222604793023438326057947080,
           10888921199013108256273217849220288099469,
           21777867098750378053090719992535194323122,
           43555791130508074212402605946357660870135,
           87111696127030784637247543815289866182332])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(131)

if __name__=="__main__":
    unittest.main()
