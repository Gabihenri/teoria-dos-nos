import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_222_162set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7222",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7222Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(162,162),1-sum((161-r)*ah.C(162,r) for r in range(2,161)))
        self.assertEqual(ah.deficit(162,161),-sum((161-r)*ah.C(161,r) for r in range(2,161)))
    def test_delta_identity(self):
        for m in range(162,187):
            self.assertEqual(ah.delta(m),ah.C(m,162)-ah.C(m,161)-sum(ah.C(m,r) for r in range(2,161)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(480,487)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(483,496):
            self.assertGreater(ah.delta(m+1)*ah.C(m,161),ah.delta(m)*ah.C(m+1,161))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(483),24973988402527823297174208508529402973584431993518469520372002116817641386123927004340011590624425800863502042201030898321576291071538113160490789)
        with self.assertRaises(ValueError): ah.universal_bound(482)
if __name__=="__main__": unittest.main()
