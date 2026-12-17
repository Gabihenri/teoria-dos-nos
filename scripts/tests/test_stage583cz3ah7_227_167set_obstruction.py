import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_227_167set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7227",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7227Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(167,167),1-sum((166-r)*ah.C(167,r) for r in range(2,166)))
        self.assertEqual(ah.deficit(167,166),-sum((166-r)*ah.C(166,r) for r in range(2,166)))
    def test_delta_identity(self):
        for m in range(167,192):
            self.assertEqual(ah.delta(m),ah.C(m,167)-ah.C(m,166)-sum(ah.C(m,r) for r in range(2,166)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(495,502)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(498,511):
            self.assertGreater(ah.delta(m+1)*ah.C(m,166),ah.delta(m)*ah.C(m+1,166))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(498),818347651974033930113433078761924908856180427023583224173728739122897540180578654586786641570544091543517906409164654462569819724521008590305468966828)
        with self.assertRaises(ValueError): ah.universal_bound(497)
if __name__=="__main__": unittest.main()
