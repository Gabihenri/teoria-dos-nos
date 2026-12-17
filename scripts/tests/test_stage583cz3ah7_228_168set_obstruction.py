import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_228_168set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7228",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7228Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(168,168),1-sum((167-r)*ah.C(168,r) for r in range(2,167)))
        self.assertEqual(ah.deficit(168,167),-sum((167-r)*ah.C(167,r) for r in range(2,167)))
    def test_delta_identity(self):
        for m in range(168,193):
            self.assertEqual(ah.delta(m),ah.C(m,168)-ah.C(m,167)-sum(ah.C(m,r) for r in range(2,167)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(498,505)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(501,514):
            self.assertGreater(ah.delta(m+1)*ah.C(m,167),ah.delta(m)*ah.C(m+1,167))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(501),6546781215792273450320200024875886590444691091876526405494718212143794986062122529352106367119366153313975356238072329618992304657676204543865293726549)
        with self.assertRaises(ValueError): ah.universal_bound(500)
if __name__=="__main__": unittest.main()
