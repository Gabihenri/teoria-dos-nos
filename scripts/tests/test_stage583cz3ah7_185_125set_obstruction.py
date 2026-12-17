import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_185_125set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7185",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7185Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(125,125),1-sum((124-r)*ah.C(125,r) for r in range(2,124)))
        self.assertEqual(ah.deficit(125,124),-sum((124-r)*ah.C(124,r) for r in range(2,124)))
    def test_delta_exact(self):
        expected=[
        -2894571962536281402515847836702564551092751813911534062009318489759227973894509167247209099639122606,
        -2260585321168737572543739304715018041543912537357997899921450357940323931097613862481873788902302733,
        -275425330323116328760506718648439034510951242286480408246285919185009338046220717989303897027048588,
        4232058784973181677065949836427734800478158826655835368575274587462213790889182854266894044716571701]
        self.assertEqual([ah.delta(m) for m in range(369,373)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (369,370,371)))
        self.assertGreater(ah.delta(372),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(372,385):
            self.assertGreater(ah.delta(m+1)*ah.C(m,124),ah.delta(m)*ah.C(m+1,124))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(372),9619630419007468160475246099682821631018389280049120236373540248773388712890495026509579728353338924387451544776)
        with self.assertRaises(ValueError): ah.universal_bound(371)
if __name__=="__main__": unittest.main()
