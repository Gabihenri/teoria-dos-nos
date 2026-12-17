import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_119_59set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7119",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7119Tests(unittest.TestCase):
    def test_fifty_eight_generator_star_exception(self):
        counts=[0]*58
        counts[0]=58
        self.assertEqual(ah.generated_59sets_upper_bound(*counts),
                         sum(ah.C(58,r) for r in range(2,58))+1)

    def test_direct_fifty_ninth_set_generator(self):
        counts=[0]*57+[1]
        self.assertEqual(ah.generated_59sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_59"],rows[0]["target_D59"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(59,173)-ah.deficit(58,173),
                         -301521452713030960630189013934702817501569122)
        self.assertEqual(ah.deficit(59,174)-ah.deficit(58,174),
                         2127886850283175536449657559604223656444494303)
        for m in range(174,185):
            self.assertGreaterEqual(ah.deficit(59,m),ah.deficit(58,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(174,179)],
          [23945225337785256056053455748260772781279383693089640,
           47890452803457362395282447946179105166782423830683327,
           95780912593618181066153426501708917015641451997997606,
           191561841203005271474580303535180049993235796444186197,
           383123714437548361633707508133884531910377377784744388])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(173)

if __name__=="__main__":
    unittest.main()
