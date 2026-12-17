import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_118_58set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7118",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7118Tests(unittest.TestCase):
    def test_fifty_seven_generator_star_exception(self):
        counts=[0]*57
        counts[0]=57
        self.assertEqual(ah.generated_58sets_upper_bound(*counts),
                         sum(ah.C(57,r) for r in range(2,57))+1)

    def test_direct_fifty_eighth_set_generator(self):
        counts=[0]*56+[1]
        self.assertEqual(ah.generated_58sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_58"],rows[0]["target_D58"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(58,170)-ah.deficit(57,170),
                         -46485520397732241601510052240321837728888741)
        self.assertEqual(ah.deficit(58,171)-ah.deficit(57,171),
                         322168950970614652670139179047800442086520148)
        for m in range(171,182):
            self.assertGreaterEqual(ah.deficit(58,m),ah.deficit(57,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(171,176)],
          [2993152703579026505743375251329969925910599301337231,
           5986305729327003982101403172799118899621640689204015,
           11972612518131901671511247559035879423288283095755415,
           23945227465672106339228992197918332385503040137583943,
           47890459790160818670870978555529811848859028167304479])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(170)

if __name__=="__main__":
    unittest.main()
