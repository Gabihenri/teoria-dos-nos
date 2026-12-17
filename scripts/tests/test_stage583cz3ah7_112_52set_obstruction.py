import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_112_52set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7112",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7112Tests(unittest.TestCase):
    def test_fifty_one_generator_star_exception(self):
        counts=[0]*51
        counts[0]=51
        self.assertEqual(ah.generated_52sets_upper_bound(*counts),
                         sum(ah.C(51,r) for r in range(2,51))+1)

    def test_direct_fifty_second_set_generator(self):
        counts=[0]*50+[1]
        self.assertEqual(ah.generated_52sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_52"],rows[0]["target_D52"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(52,152)-ah.deficit(51,152),
                         -633367932137781148034910299119169799075)
        self.assertEqual(ah.deficit(52,153)-ah.deficit(51,153),
                         3907685366853949262747009511423970054618)
        for m in range(153,164):
            self.assertGreaterEqual(ah.deficit(52,m),ah.deficit(51,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(153,158)],
          [11417949239883140021627737975170706013402204663,
           22835902387451646897204738697350923450774471441,
           45671817764695258631819561705550979411798712431,
           91343665377231095452754340857032441746988638589,
           182687390450143347283739116605925849340759696931])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(152)

if __name__=="__main__":
    unittest.main()
