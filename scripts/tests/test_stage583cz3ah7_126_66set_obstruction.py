import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_126_66set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7126",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7126Tests(unittest.TestCase):
    def test_sixty_five_generator_star_exception(self):
        counts=[0]*65
        counts[0]=65
        self.assertEqual(ah.generated_66sets_upper_bound(*counts),
                         sum(ah.C(65,r) for r in range(2,65))+1)

    def test_direct_sixty_sixth_set_generator(self):
        counts=[0]*64+[1]
        self.assertEqual(ah.generated_66sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_66"],rows[0]["target_D66"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(66,194)-ah.deficit(65,194),
                         -148108926599713694913440257767760949757319980394183)
        self.assertEqual(ah.deficit(66,195)-ah.deficit(65,195),
                         1176368360064212982773464958453780097514983079833533)
        for m in range(195,206):
            self.assertGreaterEqual(ah.deficit(66,m),ah.deficit(65,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(195,200)],
          [50216804256013217129296146012044576424357109329913550456053,
           100433609688394794322805274797554111302494316174810180757924,
           200867223202112522037676887742383613501850824409209561817160,
           401734455156500291774270852655912332850491649036094150033357,
           803468927817551078946375859654114877394563985075383528522243])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(194)

if __name__=="__main__":
    unittest.main()
