import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_229_169set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7229",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7229Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(169,169),1-sum((168-r)*ah.C(169,r) for r in range(2,168)))
        self.assertEqual(ah.deficit(169,168),-sum((168-r)*ah.C(168,r) for r in range(2,168)))
    def test_delta_identity(self):
        for m in range(169,194):
            self.assertEqual(ah.delta(m),ah.C(m,169)-ah.C(m,168)-sum(ah.C(m,r) for r in range(2,168)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(501,508)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(504,517):
            self.assertGreater(ah.delta(m+1)*ah.C(m,168),ah.delta(m)*ah.C(m+1,168))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(504),52374249726338201048203861552320717910376917124316173327500855745153853230706313712594073049400788642932010744039761864648501012649363108696200621241840)
        with self.assertRaises(ValueError): ah.universal_bound(503)
if __name__=="__main__": unittest.main()
