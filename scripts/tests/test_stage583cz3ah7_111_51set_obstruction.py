import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_111_51set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7111",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7111Tests(unittest.TestCase):
    def test_fifty_generator_star_exception(self):
        counts=[0]*50
        counts[0]=50
        self.assertEqual(ah.generated_51sets_upper_bound(*counts),
                         sum(ah.C(50,r) for r in range(2,50))+1)

    def test_direct_fifty_first_set_generator(self):
        counts=[0]*49+[1]
        self.assertEqual(ah.generated_51sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_51"],rows[0]["target_D51"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(51,149)-ah.deficit(50,149),
                         -98145973521117753133172454792733060866)
        self.assertEqual(ah.deficit(51,150)-ah.deficit(50,150),
                         593067304319801054292095654372546260399)
        for m in range(150,161):
            self.assertGreaterEqual(ah.deficit(51,m),ah.deficit(50,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(150,155)],
          [1427242785407283825170629310826755499729688424,
           2854486163881871970142312913749165372005644447,
           5708974303257603941923294970130203447116199070,
           11417953147568506875577000722180217437372259281,
           22835915377243611734614823008200055961024233444])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(149)

if __name__=="__main__":
    unittest.main()
