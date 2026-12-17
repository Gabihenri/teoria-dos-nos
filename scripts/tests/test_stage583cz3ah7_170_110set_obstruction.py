import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_170_110set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7170",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7170Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(110,110),1-sum((109-r)*ah.C(110,r) for r in range(2,109)))
        self.assertEqual(ah.deficit(110,109),-sum((109-r)*ah.C(109,r) for r in range(2,109)))
    def test_delta_exact(self):
        expected=[
        -1278123272483777516113005274010584120826987033845048764598113080322989385645198467955259,
        -1002912351724770335970767398069102986658855173581274007429109442509207987773180325177402,
        -136070581953596130152816189714423721934696863513038220138541353927858550942303618916729,
        1834563364690772903138338584951865737988425612846297498934719855976731240584019233072616]
        self.assertEqual([ah.delta(m) for m in range(324,328)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (324,325,326)))
        self.assertGreater(ah.delta(327),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(327,337):
            self.assertGreater(ah.delta(m+1)*ah.C(m,109),ah.delta(m)*ah.C(m+1,109))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(327),273406340583044797113620800203045705990273993170769596430300159806143117321785408350228052665887199)
        with self.assertRaises(ValueError): ah.universal_bound(326)
if __name__=="__main__": unittest.main()
