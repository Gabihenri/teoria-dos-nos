import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_89_29set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah789",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH789Tests(unittest.TestCase):
    def test_twenty_eight_generator_star_exception(self):
        counts=[0]*28
        counts[0]=28
        self.assertEqual(ah.generated_29sets_upper_bound(*counts),2**28-29)

    def test_direct_twenty_nine_set_generator(self):
        counts=[0]*27+[1]
        self.assertEqual(ah.generated_29sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],29)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_29"],rows[0]["target_D29"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(29,83)-ah.deficit(28,83),-201703931880535426156)
        self.assertEqual(ah.deficit(29,84)-ah.deficit(28,84),650994593898866312261)
        for m in range(84,101):
            self.assertGreaterEqual(ah.deficit(29,m),ah.deficit(28,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(84,89)],
          [19337165403741411803361800,38674981802076722473038045,
           77352319995798902615867394,154710138952159782805165967,
           309431275825443520757191996])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(83)

if __name__=="__main__":
    unittest.main()
