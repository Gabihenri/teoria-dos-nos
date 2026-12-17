import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_121_61set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7121",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7121Tests(unittest.TestCase):
    def test_sixty_generator_star_exception(self):
        counts=[0]*60
        counts[0]=60
        self.assertEqual(ah.generated_61sets_upper_bound(*counts),
                         sum(ah.C(60,r) for r in range(2,60))+1)

    def test_direct_sixty_first_set_generator(self):
        counts=[0]*59+[1]
        self.assertEqual(ah.generated_61sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_61"],rows[0]["target_D61"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(61,179)-ah.deficit(60,179),
                         -12709775008902268986015721289474616037970345804)
        self.assertEqual(ah.deficit(61,180)-ah.deficit(60,180),
                         92912636348252006133639340099008948737197454613)
        for m in range(180,191):
            self.assertGreaterEqual(ah.deficit(61,m),ah.deficit(60,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(180,185)],
          [1532494778279388324222207866207031815141776843962832456,
           3064989649471412996696421866053403729292502425123129965,
           6129979603100285055953400105056270334561083137779325874,
           12259959903020140023210700076368539415745524202599998215,
           24519921199679419869029199885249076324737764259282678684])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(179)

if __name__=="__main__":
    unittest.main()
