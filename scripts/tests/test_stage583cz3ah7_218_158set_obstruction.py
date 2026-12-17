import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_218_158set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7218",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7218Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(158,158),1-sum((157-r)*ah.C(158,r) for r in range(2,157)))
        self.assertEqual(ah.deficit(158,157),-sum((157-r)*ah.C(157,r) for r in range(2,157)))
    def test_delta_identity(self):
        for m in range(158,183):
            self.assertEqual(ah.delta(m),ah.C(m,158)-ah.C(m,157)-sum(ah.C(m,r) for r in range(2,157)))
    def test_delta_signs_and_first_threshold(self):
        values=[ah.delta(m) for m in range(468,475)]
        self.assertTrue(all(x<0 for x in values[:3]))
        self.assertGreater(values[3],0)
        self.assertTrue(all(x>0 for x in values[4:]))
    def test_exact_normalized_monotonicity(self):
        for m in range(471,484):
            self.assertGreater(ah.delta(m+1)*ah.C(m,157),ah.delta(m)*ah.C(m+1,157))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(471),6097165137335865153992541162782252238064871662632625564800665698137950718626752866796846865421377536261439667676974934976497603732630876831663)
        with self.assertRaises(ValueError): ah.universal_bound(470)
if __name__=="__main__": unittest.main()
