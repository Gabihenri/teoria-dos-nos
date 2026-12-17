import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_230_170set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7230",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7230Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(170,170),1-sum((169-r)*ah.C(170,r) for r in range(2,169)))
        self.assertEqual(ah.deficit(170,169),-sum((169-r)*ah.C(169,r) for r in range(2,169)))
    def test_delta_identity(self):
        for m in range(170,195):
            self.assertEqual(ah.delta(m),ah.C(m,170)-ah.C(m,169)-sum(ah.C(m,r) for r in range(2,169)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(504,511)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(507,520):
            self.assertGreater(ah.delta(m+1)*ah.C(m,169),ah.delta(m)*ah.C(m+1,169))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(507),418993997810705698359403295913409158456722004532230646187549489729878947742377786546456686369975517208406176742657638593863103762743479173899794656119373)
        with self.assertRaises(ValueError): ah.universal_bound(506)
if __name__=="__main__": unittest.main()
