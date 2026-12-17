import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_182_122set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7182",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7182Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(122,122),1-sum((121-r)*ah.C(122,r) for r in range(2,121)))
        self.assertEqual(ah.deficit(122,121),-sum((121-r)*ah.C(121,r) for r in range(2,121)))
    def test_delta_exact(self):
        expected=[
        -9766292273597859876828084292926344620499902756225681345101655184471437512346106442495100110572983,
        -7633816489769604162804872824100335897067515369291342574964000243808021087251557470353218264586326,
        -949448750436449231285353081558673270269841599646794277923363970370434603116192925093268241445813,
        14231339089174400683110092931668141423067780913657010497054760915824203223774042893543651027970812]
        self.assertEqual([ah.delta(m) for m in range(360,364)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (360,361,362)))
        self.assertGreater(ah.delta(363),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(363,376):
            self.assertGreater(ah.delta(m+1)*ah.C(m,121),ah.delta(m)*ah.C(m+1,121))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(363),18788340662075782524313034417329168496136860925563908132101065664628945160502044960732532643141864167040448831)
        with self.assertRaises(ValueError): ah.universal_bound(362)
if __name__=="__main__": unittest.main()
