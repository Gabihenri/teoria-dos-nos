import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_164_104set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7164",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7164Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(104,104),1-sum((103-r)*ah.C(104,r) for r in range(2,103)))
        self.assertEqual(ah.deficit(104,103),-sum((103-r)*ah.C(103,r) for r in range(2,103)))
    def test_delta_exact(self):
        expected=[
        -14719297574589273584516773355322443476671063039477494043080696611928243297276331349,
        -11575525337772984810229161256115177631142411440841822796315091499791622496250280004,
        -1645315647696920035544807474816156195950264474229756400540713865120839980034554115,
        20942660370133625558739760531551492409676461257012918434882803343225713005197464302]
        self.assertEqual([ah.delta(m) for m in range(306,310)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (306,307,308)))
        self.assertGreater(ah.delta(309),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(309,319):
            self.assertGreater(ah.delta(m+1)*ah.C(m,103),ah.delta(m)*ah.C(m+1,103))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(309),1042962419713789364456661428804486448552287729374082119480039000813749697371381875622340319219)
        with self.assertRaises(ValueError): ah.universal_bound(308)
if __name__=="__main__": unittest.main()
