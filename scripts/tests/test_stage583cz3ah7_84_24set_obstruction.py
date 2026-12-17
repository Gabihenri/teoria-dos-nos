import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_84_24set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah784",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH784Tests(unittest.TestCase):
    def test_twenty_three_generator_star_exception(self):
        counts=[0]*23
        counts[0]=23
        self.assertEqual(ah.generated_24sets_upper_bound(*counts),2**23-24)

    def test_direct_twenty_four_set_generator(self):
        counts=[0]*22+[1]
        self.assertEqual(ah.generated_24sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],24)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_24"],rows[0]["target_D24"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(68)-ah.previous_deficit(68),-21898303095065155)
        self.assertEqual(ah.no_singleton_deficit(69)-ah.previous_deficit(69),56448141795968702)
        for m in range(69,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(69,74)],
          [589792149387519150019,1179640746916834270189,
           2359494634865246578263,4719490202137894198177,
           9439982269090590478115])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(68)

if __name__=="__main__":
    unittest.main()
