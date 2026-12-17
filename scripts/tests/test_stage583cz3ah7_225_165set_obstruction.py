import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_225_165set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7225",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7225Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(165,165),1-sum((164-r)*ah.C(165,r) for r in range(2,164)))
        self.assertEqual(ah.deficit(165,164),-sum((164-r)*ah.C(164,r) for r in range(2,164)))
    def test_delta_identity(self):
        for m in range(165,190):
            self.assertEqual(ah.delta(m),ah.C(m,165)-ah.C(m,164)-sum(ah.C(m,r) for r in range(2,164)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(489,496)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(492,505):
            self.assertGreater(ah.delta(m+1)*ah.C(m,164),ah.delta(m)*ah.C(m+1,164))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(492),12786682062094269854824093850265613992619605399173054939574146939563691298075770994273879934415315390641178688679132588259523669276600924943949013736)
        with self.assertRaises(ValueError): ah.universal_bound(491)
if __name__=="__main__": unittest.main()
