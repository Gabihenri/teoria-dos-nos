import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_125_65set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7125",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7125Tests(unittest.TestCase):
    def test_sixty_four_generator_star_exception(self):
        counts=[0]*64
        counts[0]=64
        self.assertEqual(ah.generated_65sets_upper_bound(*counts),
                         sum(ah.C(64,r) for r in range(2,64))+1)

    def test_direct_sixty_fifth_set_generator(self):
        counts=[0]*63+[1]
        self.assertEqual(ah.generated_65sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_65"],rows[0]["target_D65"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(65,191)-ah.deficit(64,191),
                         -22741568870363531880593074752187734356668482322004)
        self.assertEqual(ah.deficit(65,192)-ah.deficit(64,192),
                         177752783056357033105422496143914636920447031364855)
        for m in range(192,203):
            self.assertGreaterEqual(ah.deficit(65,m),ah.deficit(64,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(192,197)],
          [6277100279926273060569749065250882276087356617681165880192,
           12554200737605329177496531235924260696089350155809363137143,
           25108402053952145264791225549302159328298079786296785024824,
           50216805432381577193509128785509534878137206844896630289586,
           100433613513717727714871612944829502199356508234399381046888])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(191)

if __name__=="__main__":
    unittest.main()
