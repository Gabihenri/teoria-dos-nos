import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_162_102set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7162",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7162Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(102,102),1-sum((101-r)*ah.C(102,r) for r in range(2,101)))
        self.assertEqual(ah.deficit(102,101),-sum((101-r)*ah.C(101,r) for r in range(2,101)))
    def test_delta_exact(self):
        expected=[
        -332768626076599458992413516701701537220811264638063713335489982507475792310122763,
        -261901893654017715812104889516157337664252503480781988050999994397134041587435826,
        -37826815675021264208252317792070808248551495903968068003544104170415761363368713,
        471977135191637615462671309544789905361650591548011491775500139257688630956374132]
        self.assertEqual([ah.delta(m) for m in range(300,304)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (300,301,302)))
        self.assertGreater(ah.delta(303),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(303,313):
            self.assertGreater(ah.delta(m+1)*ah.C(m,101),ah.delta(m)*ah.C(m+1,101))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(303),16296287806855380306970417822241541191412595516223788918788348726477095876894701751766877991)
        with self.assertRaises(ValueError): ah.universal_bound(302)
if __name__=="__main__": unittest.main()
