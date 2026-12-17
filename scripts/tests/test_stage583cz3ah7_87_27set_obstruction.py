import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_87_27set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah787",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH787Tests(unittest.TestCase):
    def test_twenty_six_generator_star_exception(self):
        counts=[0]*26
        counts[0]=26
        self.assertEqual(ah.generated_27sets_upper_bound(*counts),2**26-27)

    def test_direct_twenty_seven_set_generator(self):
        counts=[0]*25+[1]
        self.assertEqual(ah.generated_27sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],27)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_27"],rows[0]["target_D27"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit_27(77)-ah.deficit_26(77),-5190428943876036042)
        self.assertEqual(ah.deficit_27(78)-ah.deficit_26(78),15406654921867780823)
        for m in range(78,101):
            self.assertGreaterEqual(ah.deficit_27(m),ah.deficit_26(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(78,83)],
          [302096503751116516735448,604208414157154901253591,
           1208473429136963157923630,2417079278914628875436561,
           4834423399110662870049748])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(77)

if __name__=="__main__":
    unittest.main()
