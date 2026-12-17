import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_93_33set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah793",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH793Tests(unittest.TestCase):
    def test_thirty_two_generator_star_exception(self):
        counts=[0]*32
        counts[0]=32
        self.assertEqual(ah.generated_33sets_upper_bound(*counts),2**32-33)

    def test_direct_thirty_three_set_generator(self):
        counts=[0]*31+[1]
        self.assertEqual(ah.generated_33sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],33)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_33"],rows[0]["target_D33"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(33,95)-ah.deficit(32,95),-313410174569504597226100)
        self.assertEqual(ah.deficit(33,96)-ah.deficit(32,96),1173285576498364527360215)
        for m in range(96,108):
            self.assertGreaterEqual(ah.deficit(33,m),ah.deficit(32,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(96,101)],
          [79218133388678113446432709056,
           158437440062932725257392781207,
           316879026802944084617562098168,
           633767690116005336096454309586,
           1267554653252245005915568842664])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(95)

if __name__=="__main__":
    unittest.main()
