import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_220_160set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7220",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7220Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(160,160),1-sum((159-r)*ah.C(160,r) for r in range(2,159)))
        self.assertEqual(ah.deficit(160,159),-sum((159-r)*ah.C(159,r) for r in range(2,159)))
    def test_delta_identity(self):
        for m in range(160,185):
            self.assertEqual(ah.delta(m),ah.C(m,160)-ah.C(m,159)-sum(ah.C(m,r) for r in range(2,159)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(474,481)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(477,490):
            self.assertGreater(ah.delta(m+1)*ah.C(m,159),ah.delta(m)*ah.C(m+1,159))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(477),390218568789496470016125640043861753078490969148373025987493865732106872868291871747890072855940010829639656252538955629483137715442433963186609)
        with self.assertRaises(ValueError): ah.universal_bound(476)
if __name__=="__main__": unittest.main()
