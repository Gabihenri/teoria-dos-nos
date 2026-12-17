import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_161_101set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7161",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7161Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(101,101),1-sum((100-r)*ah.C(101,r) for r in range(2,100)))
        self.assertEqual(ah.deficit(101,100),-sum((100-r)*ah.C(100,r) for r in range(2,100)))
    def test_delta_exact(self):
        expected=[
        -50045625619088212167827586944409238850453797039648592732409855371688609325722270,
        -39403794901631668577947565860139130245512008377831580532814668513390193417479437,
        -5737440355625611031463345083726965373012362052484372096992962947846514028002852,
        70866732422581743180308627185544199556558761157281725284489988110341750722687237]
        self.assertEqual([ah.delta(m) for m in range(297,301)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (297,298,299)))
        self.assertGreater(ah.delta(300),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(300,310):
            self.assertGreater(ah.delta(m+1)*ah.C(m,101),ah.delta(m)*ah.C(m+1,101))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(300),2037035975760742050705884585263043652678771856364700045387703239655085004978685303383052376)
        with self.assertRaises(ValueError): ah.universal_bound(299)
if __name__=="__main__": unittest.main()
