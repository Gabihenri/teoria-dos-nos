import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_86_26set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah786",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH786Tests(unittest.TestCase):
    def test_twenty_five_generator_star_exception(self):
        counts=[0]*25
        counts[0]=25
        self.assertEqual(ah.generated_26sets_upper_bound(*counts),2**25-26)

    def test_direct_twenty_six_set_generator(self):
        counts=[0]*24+[1]
        self.assertEqual(ah.generated_26sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],26)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_26"],rows[0]["target_D26"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(74)-ah.previous_deficit(74),-836084768772071725)
        self.assertEqual(ah.no_singleton_deficit(75)-ah.previous_deficit(75),2373103319467309832)
        for m in range(75,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(75,80)],
          [37758029743737859912743,75518432590795187137043,
           151045656661086320348779,302111910406038384516271,
           604265014979808256668143])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(74)

if __name__=="__main__":
    unittest.main()
