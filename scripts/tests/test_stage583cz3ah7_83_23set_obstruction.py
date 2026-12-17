import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_83_23set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah783",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH783Tests(unittest.TestCase):
    def test_twenty_two_generator_star_exception(self):
        counts=[0]*22
        counts[0]=22
        self.assertEqual(ah.generated_23sets_upper_bound(*counts),2**22-23)

    def test_direct_twenty_three_set_generator(self):
        counts=[0]*21+[1]
        self.assertEqual(ah.generated_23sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],23)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_23"],rows[0]["target_D23"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.no_singleton_deficit(65)-ah.previous_deficit(65),-3562392814336712)
        self.assertEqual(ah.no_singleton_deficit(66)-ah.previous_deficit(66),8717228978436111)
        for m in range(66,101):
            self.assertGreaterEqual(ah.no_singleton_deficit(m),ah.previous_deficit(m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(66,71)],
          [73708603652922795940,147425924534824029311,
           294885125542212041718,589848597529315118721,
           1179853887948412306604])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(65)

if __name__=="__main__":
    unittest.main()
