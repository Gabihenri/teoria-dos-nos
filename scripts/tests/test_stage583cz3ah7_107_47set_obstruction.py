import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_107_47set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7107",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7107Tests(unittest.TestCase):
    def test_forty_six_generator_star_exception(self):
        counts=[0]*46
        counts[0]=46
        self.assertEqual(ah.generated_47sets_upper_bound(*counts),2**46-47)

    def test_direct_forty_seventh_set_generator(self):
        counts=[0]*45+[1]
        self.assertEqual(ah.generated_47sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_47"],rows[0]["target_D47"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(47,137)-ah.deficit(46,137),-57086051564325905656906676951758038)
        self.assertEqual(ah.deficit(47,138)-ah.deficit(46,138),315923089249035144924387458590309387)
        for m in range(138,149):
            self.assertGreaterEqual(ah.deficit(47,m),ah.deficit(46,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(138,143)],
          [348446517768669027594835380302990867648592,
           696893351460427304224815684993440325612643,
           1393787764862225484206877456962610325675638,
           2787577975022417131210434814274061380040169,
           5575160840640766588014229429245804217451868])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(137)

if __name__=="__main__":
    unittest.main()
