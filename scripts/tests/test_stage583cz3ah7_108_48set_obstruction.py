import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_108_48set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7108",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7108Tests(unittest.TestCase):
    def test_forty_seven_generator_star_exception(self):
        counts=[0]*47
        counts[0]=47
        self.assertEqual(ah.generated_48sets_upper_bound(*counts),2**47-48)

    def test_direct_forty_eighth_set_generator(self):
        counts=[0]*46+[1]
        self.assertEqual(ah.generated_48sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_48"],rows[0]["target_D48"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(48,140)-ah.deficit(47,140),-367085247435922462705628246344518267)
        self.assertEqual(ah.deficit(48,141)-ah.deficit(47,141),2078212718726874217194720594384164326)
        for m in range(141,152):
            self.assertGreaterEqual(ah.deficit(48,m),ah.deficit(47,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(141,146)],
          [2787575896809698404336217619553466995875843,
           5575153871832115535546652433827528375922357,
           11150314712472882123560881863073332593380615,
           22300645464449468094257540085660829314008345,
           44601323007906343882786632890349986882504387])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(140)

if __name__=="__main__":
    unittest.main()
