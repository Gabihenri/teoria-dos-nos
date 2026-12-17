import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_94_34set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah794",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH794Tests(unittest.TestCase):
    def test_thirty_three_generator_star_exception(self):
        counts=[0]*33
        counts[0]=33
        self.assertEqual(ah.generated_34sets_upper_bound(*counts),2**33-34)

    def test_direct_thirty_four_set_generator(self):
        counts=[0]*32+[1]
        self.assertEqual(ah.generated_34sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],34)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_34"],rows[0]["target_D34"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(34,98)-ah.deficit(33,98),-1977838477250926859629319)
        self.assertEqual(ah.deficit(34,99)-ah.deficit(33,99),7658671639915934470480893)
        for m in range(99,111):
            self.assertGreaterEqual(ah.deficit(34,m),ah.deficit(33,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(99,104)],
          [633760031444365420161983828693,
           1267527721560370756258438141348,
           2535082374812615762174006987112,
           5070227280433304216041521454237,
           10140579622482753815470057865299])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(98)

if __name__=="__main__":
    unittest.main()
