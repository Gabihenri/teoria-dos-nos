import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_223_163set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7223",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7223Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(163,163),1-sum((162-r)*ah.C(163,r) for r in range(2,162)))
        self.assertEqual(ah.deficit(163,162),-sum((162-r)*ah.C(162,r) for r in range(2,162)))
    def test_delta_identity(self):
        for m in range(163,188):
            self.assertEqual(ah.delta(m),ah.C(m,163)-ah.C(m,162)-sum(ah.C(m,r) for r in range(2,162)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(483,490)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(486,499):
            self.assertGreater(ah.delta(m+1)*ah.C(m,162),ah.delta(m)*ah.C(m+1,162))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(486),199791907220222736292701745268411251951722932360749064678741505568360428027340063541881723869049395762376052342651304100992670447600122926939283748)
        with self.assertRaises(ValueError): ah.universal_bound(485)
if __name__=="__main__": unittest.main()
