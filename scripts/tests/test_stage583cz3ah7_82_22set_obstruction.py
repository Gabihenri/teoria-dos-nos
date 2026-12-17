import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_82_22set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah782",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH782Tests(unittest.TestCase):
    def test_twenty_one_generator_star_exception(self):
        counts=[0]*21
        counts[0]=21
        self.assertEqual(ah.generated_22sets_upper_bound(*counts),2**21-22)

    def test_direct_twenty_two_set_generator(self):
        counts=[0]*20+[1]
        self.assertEqual(ah.generated_22sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],22)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_22"],rows[0]["target_D22"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(62)-ah.previous_deficit(62),-581758762870903)
        self.assertEqual(ah.no_singleton_deficit(63)-ah.previous_deficit(63),1347340238109317)
        for m in range(63,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(63,68)],
          [9211155102834484241,18423657545907078996,
           36852520630054228964,73717320881901232051,
           147459201007388011067])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(62)

if __name__=="__main__":
    unittest.main()
