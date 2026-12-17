import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_216_156set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7216",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7216Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(156,156),1-sum((155-r)*ah.C(156,r) for r in range(2,155)))
        self.assertEqual(ah.deficit(156,155),-sum((155-r)*ah.C(155,r) for r in range(2,155)))
    def test_delta_identity(self):
        for m in range(156,181):
            self.assertEqual(ah.delta(m),ah.C(m,156)-ah.C(m,155)-sum(ah.C(m,r) for r in range(2,155)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(462,469)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(465,478):
            self.assertGreater(ah.delta(m+1)*ah.C(m,155),ah.delta(m)*ah.C(m+1,155))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(465),95268205270872508684395243056666736158755904970231261357401444836613770766559492256119003356222946715096602369370388992255582010310536422647)
        with self.assertRaises(ValueError): ah.universal_bound(464)
if __name__=="__main__": unittest.main()
