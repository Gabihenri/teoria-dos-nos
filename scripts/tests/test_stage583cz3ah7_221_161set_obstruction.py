import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_221_161set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7221",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7221Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(161,161),1-sum((160-r)*ah.C(161,r) for r in range(2,160)))
        self.assertEqual(ah.deficit(161,160),-sum((160-r)*ah.C(160,r) for r in range(2,160)))
    def test_delta_identity(self):
        for m in range(161,186):
            self.assertEqual(ah.delta(m),ah.C(m,161)-ah.C(m,160)-sum(ah.C(m,r) for r in range(2,160)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(477,484)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(480,493):
            self.assertGreater(ah.delta(m+1)*ah.C(m,160),ah.delta(m)*ah.C(m+1,160))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(480),3121748550315975110708649313922862043546732517104835119469665617776509274325658646595966132621434241954419423137139941328251502823186939289580736)
        with self.assertRaises(ValueError): ah.universal_bound(479)
if __name__=="__main__": unittest.main()
