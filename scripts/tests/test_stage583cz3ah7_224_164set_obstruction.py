import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_224_164set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7224",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7224Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(164,164),1-sum((163-r)*ah.C(164,r) for r in range(2,163)))
        self.assertEqual(ah.deficit(164,163),-sum((163-r)*ah.C(163,r) for r in range(2,163)))
    def test_delta_identity(self):
        for m in range(164,189):
            self.assertEqual(ah.delta(m),ah.C(m,164)-ah.C(m,163)-sum(ah.C(m,r) for r in range(2,163)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(486,493)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(489,502):
            self.assertGreater(ah.delta(m+1)*ah.C(m,163),ah.delta(m)*ah.C(m+1,163))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(489),1598335257761782893211376590784488008826615309504813564043383874326019225456947586694610042580620992309900627090732058462236988960466707718560489320)
        with self.assertRaises(ValueError): ah.universal_bound(488)
if __name__=="__main__": unittest.main()
