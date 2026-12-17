import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_100_40set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7100",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7100Tests(unittest.TestCase):
    def test_thirty_nine_generator_star_exception(self):
        counts=[0]*39
        counts[0]=39
        self.assertEqual(ah.generated_40sets_upper_bound(*counts),2**39-40)

    def test_direct_fortieth_set_generator(self):
        counts=[0]*38+[1]
        self.assertEqual(ah.generated_40sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],40)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_40"],rows[0]["target_D40"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(40,116)-ah.deficit(39,116),-129390118372839936222796310261)
        self.assertEqual(ah.deficit(40,117)-ah.deficit(39,117),600545691313214690884006652448)
        for m in range(117,131):
            self.assertGreaterEqual(ah.deficit(40,m),ah.deficit(39,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(117,122)],
          [166148453258497943355463193478933845,
           332297507062687199925617270964524467,
           664597074542685085175179639541631165,
           1329198911695051732068670594831294751,
           2658407348609466606820540778085241859])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(116)

if __name__=="__main__":
    unittest.main()
