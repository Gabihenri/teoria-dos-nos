import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_169_109set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7169",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7169Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(109,109),1-sum((108-r)*ah.C(109,r) for r in range(2,108)))
        self.assertEqual(ah.deficit(109,108),-sum((108-r)*ah.C(108,r) for r in range(2,108)))
    def test_delta_exact(self):
        expected=[
        -192005582667746037512341967955155173184599152945533819809572958691178800744287457474166,
        -150715635928087943003531217921865785417473885108180507810286764961604257828825673612653,
        -20604503747076332695618790265117931109881364638455757891778587570002621607411138963228,
        275210920759007180142237875941481134168131860263774757169003637813781397872018142778181]
        self.assertEqual([ah.delta(m) for m in range(321,325)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (321,322,323)))
        self.assertGreater(ah.delta(324),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(324,334):
            self.assertGreater(ah.delta(m+1)*ah.C(m,108),ah.delta(m)*ah.C(m+1,108))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(324),34175792572509274913636103367586004485010535797839256938199443872843428154929965666766990382886824)
        with self.assertRaises(ValueError): ah.universal_bound(323)
if __name__=="__main__": unittest.main()
