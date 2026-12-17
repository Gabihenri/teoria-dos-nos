import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_171_111set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7171",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7171Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(111,111),1-sum((110-r)*ah.C(111,r) for r in range(2,110)))
        self.assertEqual(ah.deficit(111,110),-sum((110-r)*ah.C(110,r) for r in range(2,110)))
    def test_delta_exact(self):
        expected=[
        -8509166077524461457915392726647131416178345019860403373771878317795199810275453079035384,
        -6674602712833688554777054141695265678189919407014105874837158461818468569691433845963095,
        -898771454854177585056406007410821020355248841449136937755916186032557746054768908912118,
        12230514543707886759886311439963716522824057457439108361204447911057627043523833756188235]
        self.assertEqual([ah.delta(m) for m in range(327,331)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (327,328,329)))
        self.assertGreater(ah.delta(330),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(330,341):
            self.assertGreater(ah.delta(m+1)*ah.C(m,110),ah.delta(m)*ah.C(m+1,110))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(330),2187250724684147064338542692761416704537979118654135063866365543256802218735794571157488597042648464)
        with self.assertRaises(ValueError): ah.universal_bound(329)
if __name__=="__main__": unittest.main()
