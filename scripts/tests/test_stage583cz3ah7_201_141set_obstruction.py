import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_201_141set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7201",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7201Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(141,141),1-sum((140-r)*ah.C(141,r) for r in range(2,140)))
        self.assertEqual(ah.deficit(141,140),-sum((140-r)*ah.C(140,r) for r in range(2,140)))
    def test_delta_exact(self):
        expected=[
        -44760817873560698345956498534658744387745721579578352993606429453317007792673172602054016111319122036902920994852,
        -34815428297722860196282791299468313277467036827988962455383751874206172559591372749729521048678446987018641687281,
        -3825979721061293758972989759233157898317665464817876576078103059045903724173886547141868944219641650937859701348,
        66466974456713634953761806502597537340790139586751505590410618851920394015385323413836949077056707890002394895949,
        207052882812263492379231399026258927819005749689890269923388062673852989494503743335794585119609406971882904090542]
        self.assertEqual([ah.delta(m) for m in range(417,422)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (417,418,419)))
        self.assertGreater(ah.delta(420),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(420,433):
            self.assertGreater(ah.delta(m+1)*ah.C(m,140),ah.delta(m)*ah.C(m+1,140))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(420),2707685248164322624146096520575973960570852939315931401024846962723315186475664845978590661844473945083542854623364375255926536)
        with self.assertRaises(ValueError): ah.universal_bound(419)
if __name__=="__main__": unittest.main()
