import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_90_30set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah790",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH790Tests(unittest.TestCase):
    def test_twenty_nine_generator_star_exception(self):
        counts=[0]*29
        counts[0]=29
        self.assertEqual(ah.generated_30sets_upper_bound(*counts),2**29-30)

    def test_direct_thirty_set_generator(self):
        counts=[0]*28+[1]
        self.assertEqual(ah.generated_30sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],30)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_30"],rows[0]["target_D30"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(30,86)-ah.deficit(29,86),-1262163969157637688281)
        self.assertEqual(ah.deficit(30,87)-ah.deficit(29,87),4236796592819935740576)
        for m in range(87,101):
            self.assertGreaterEqual(ah.deficit(30,m),ah.deficit(29,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(87,92)],
          [154705902155566962869425391,309416041107726745674593707,
           618847316933170266431788079,1237730145496339675389608235,
           2475531314252677635831278159])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(86)

if __name__=="__main__":
    unittest.main()
