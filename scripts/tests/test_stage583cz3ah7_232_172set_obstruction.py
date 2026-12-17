import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_232_172set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7232",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7232Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(172,172),1-sum((171-r)*ah.C(172,r) for r in range(2,171)))
        self.assertEqual(ah.deficit(172,171),-sum((171-r)*ah.C(171,r) for r in range(2,171)))
    def test_delta_identity(self):
        for m in range(172,197):
            self.assertEqual(ah.delta(m),ah.C(m,172)-ah.C(m,171)-sum(ah.C(m,r) for r in range(2,171)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(510,517)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(513,526):
            self.assertGreater(ah.delta(m+1)*ah.C(m,171),ah.delta(m)*ah.C(m+1,171))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(513),26815615859885173541325108772854207942450319522011468500326477603642593568616954824805102675507279901860624620802150172491360132721708112042070299819892276)
        with self.assertRaises(ValueError): ah.universal_bound(512)
if __name__=="__main__": unittest.main()
