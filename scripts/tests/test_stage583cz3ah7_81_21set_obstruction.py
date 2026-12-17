import importlib.util
import math
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_81_21set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah781",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH781Tests(unittest.TestCase):
    def test_twenty_generator_star_exception(self):
        counts=[0]*20
        counts[0]=20
        self.assertEqual(ah.generated_21sets_upper_bound(*counts),2**20-21)

    def test_direct_twenty_one_set_generator(self):
        counts=[0]*19+[1]
        self.assertEqual(ah.generated_21sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],21)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_21"],rows[0]["target_D21"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(59)-ah.previous_deficit(59),-95402986623992)
        self.assertEqual(ah.no_singleton_deficit(60)-ah.previous_deficit(60),208417313019147)
        for m in range(60,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(60,65)],
          [18428863084147148752,36864800251847001852,
           73741880125486777762,147488060148921147594,
           294976222327076193652])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(59)

if __name__=="__main__":
    unittest.main()
