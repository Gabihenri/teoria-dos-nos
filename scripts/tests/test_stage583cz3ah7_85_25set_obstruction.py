import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_85_25set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah785",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH785Tests(unittest.TestCase):
    def test_twenty_four_generator_star_exception(self):
        counts=[0]*24
        counts[0]=24
        self.assertEqual(ah.generated_25sets_upper_bound(*counts),2**24-25)

    def test_direct_twenty_five_set_generator(self):
        counts=[0]*23+[1]
        self.assertEqual(ah.generated_25sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],25)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_25"],rows[0]["target_D25"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(71)-ah.previous_deficit(71),-135088525566082088)
        self.assertEqual(ah.no_singleton_deficit(72)-ah.previous_deficit(72),365843881834958001)
        for m in range(72,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(72,77)],
          [4719124358256059240176,9438614560393953439937,
           18878596829484543919658,37760402847057327222575,
           75527224070291133209988])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(71)

if __name__=="__main__":
    unittest.main()
