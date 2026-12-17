import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_226_166set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7226",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7226Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(166,166),1-sum((165-r)*ah.C(166,r) for r in range(2,165)))
        self.assertEqual(ah.deficit(166,165),-sum((165-r)*ah.C(165,r) for r in range(2,165)))
    def test_delta_identity(self):
        for m in range(166,191):
            self.assertEqual(ah.delta(m),ah.C(m,166)-ah.C(m,165)-sum(ah.C(m,r) for r in range(2,165)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(492,499)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(495,508):
            self.assertGreater(ah.delta(m+1)*ah.C(m,165),ah.delta(m)*ah.C(m+1,165))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(495),102293456496754203724634861822581385882532179110806679638291821286539092532225970080623756862666355227685627772399186753528843141970694984336581232773)
        with self.assertRaises(ValueError): ah.universal_bound(494)
if __name__=="__main__": unittest.main()
