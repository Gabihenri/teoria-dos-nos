import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_215_155set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7215",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7215Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(155,155),1-sum((154-r)*ah.C(155,r) for r in range(2,154)))
        self.assertEqual(ah.deficit(155,154),-sum((154-r)*ah.C(154,r) for r in range(2,154)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(459,466)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(462,475):
            self.assertGreater(ah.delta(m+1)*ah.C(m,154),ah.delta(m)*ah.C(m+1,154))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(462),11908525658859032278418996230542312986247158522460506419857973777065664469927440391027750622687860453514038183737226664768690418361891447832)
        with self.assertRaises(ValueError): ah.universal_bound(461)
    def test_delta_identity(self):
        for m in range(155,180):
            self.assertEqual(ah.delta(m),ah.C(m,155)-ah.C(m,154)-sum(ah.C(m,r) for r in range(2,154)))
if __name__=="__main__": unittest.main()
