import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_231_171set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7231",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7231Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(171,171),1-sum((170-r)*ah.C(171,r) for r in range(2,170)))
        self.assertEqual(ah.deficit(171,170),-sum((170-r)*ah.C(170,r) for r in range(2,170)))
    def test_delta_identity(self):
        for m in range(171,196):
            self.assertEqual(ah.delta(m),ah.C(m,171)-ah.C(m,170)-sum(ah.C(m,r) for r in range(2,170)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(507,514)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(510,523):
            self.assertGreater(ah.delta(m+1)*ah.C(m,170),ah.delta(m)*ah.C(m+1,170))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(510),3351951982485646188979944067458963638520799414918899915295333800909830683698157806484895881009110081576668144202248164245252401856417914370413899715141764)
        with self.assertRaises(ValueError): ah.universal_bound(509)
if __name__=="__main__": unittest.main()
