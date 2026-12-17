import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_176_116set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7176",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7176Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(116,116),1-sum((115-r)*ah.C(116,r) for r in range(2,115)))
        self.assertEqual(ah.deficit(116,115),-sum((115-r)*ah.C(115,r) for r in range(2,115)))
    def test_delta_exact(self):
        expected=[
        -111494819752202958111927483409600838314364525208383164126706845790998476664874411017013226673,
        -87310832205268555758526910467561599489665963705839252332887338525437788641439536889701731488,
        -11331029661048989974571282939991457018985826563089076452649978459999108903615618325005639759,
        161307302098722698469898896140733196991588582764372381937434419658369157048008813599921639258]
        self.assertEqual([ah.delta(m) for m in range(342,346)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (342,343,344)))
        self.assertGreater(ah.delta(345),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(345,358):
            self.assertGreater(ah.delta(m+1)*ah.C(m,115),ah.delta(m)*ah.C(m+1,115))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(345),71671831748386666326817519131114519361793638354325415062044407438786592354865252728272283677315779053427)
        with self.assertRaises(ValueError): ah.universal_bound(344)
if __name__=="__main__": unittest.main()
