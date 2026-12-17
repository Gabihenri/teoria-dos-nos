import importlib.util
import pathlib
import unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_120_60set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7120",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7120Tests(unittest.TestCase):
    def test_fifty_nine_generator_star_exception(self):
        counts=[0]*59; counts[0]=59
        self.assertEqual(ah.generated_60sets_upper_bound(*counts),sum(ah.C(59,r) for r in range(2,59))+1)
    def test_direct_sixtieth_set_generator(self):
        counts=[0]*58+[1]
        self.assertEqual(ah.generated_60sets_upper_bound(*counts),1)
    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_60"],rows[0]["target_D60"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(60,176)-ah.deficit(59,176),-1957016662419374775423172846898684324771282071)
        self.assertEqual(ah.deficit(60,177)-ah.deficit(59,177),14058752246922898675108589369063268567676898882)
        for m in range(177,188): self.assertGreaterEqual(ah.deficit(60,m),ah.deficit(59,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(177,182)],[191561827144253024551681628426590680929967228767287315,383123668347258296026261931961770730923203025211483601,766247382784806657659969440095655262833580402996238135,1532494871192024672474213999846371914150725581160287069,3064989953628872059256978239002866605268580712656185411])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(176)
if __name__=="__main__": unittest.main()
