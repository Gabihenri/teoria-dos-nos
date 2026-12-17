import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_122_62set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7122",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7122Tests(unittest.TestCase):
    def test_sixty_one_generator_star_exception(self):
        counts=[0]*61
        counts[0]=61
        self.assertEqual(ah.generated_62sets_upper_bound(*counts),
                         sum(ah.C(61,r) for r in range(2,61))+1)

    def test_direct_sixty_second_set_generator(self):
        counts=[0]*60+[1]
        self.assertEqual(ah.generated_62sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_62"],rows[0]["target_D62"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(62,182)-ah.deficit(61,182),
                         -82592363560563870580759515045158512043579195689)
        self.assertEqual(ah.deficit(62,183)-ah.deficit(61,183),
                         614227206350740029285496483701464845883462140040)
        for m in range(183,194):
            self.assertGreaterEqual(ah.deficit(62,m),ah.deficit(61,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(183,188)],
          [12259959288792933672470670790872055714280678319137858175,
           24519919191813073695681370867240595130026202521737867187,
           49039840391492493564710570752489671454763966781020556727,
           98079685381692458983530091257463193663535870348489193579,
           196159379960799861675278082019894088835087614269874536367])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(182)

if __name__=="__main__":
    unittest.main()
