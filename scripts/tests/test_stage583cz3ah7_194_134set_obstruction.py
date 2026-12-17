import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_194_134set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7194",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7194Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(134,134),1-sum((133-r)*ah.C(134,r) for r in range(2,133)))
        self.assertEqual(ah.deficit(134,133),-sum((133-r)*ah.C(133,r) for r in range(2,133)))
    def test_delta_exact(self):
        expected=[
        -75750958870407478687239704364181531805012170357365579740886360941742970339244110502966259470713952623608285,
        -59018394949751845146746531652440325854462909677107776176040619024186765562146021402548597444991570159999066,
        -6776309450861097704371996034755418712083734136226209405488374911580281060086426918601992362452155381739419,
        111772865679107290960511247855517019366615031491961992017543890351680136537054981416074573593842855289616403]
        self.assertEqual([ah.delta(m) for m in range(396,400)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (396,397,398)))
        self.assertGreater(ah.delta(399),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(399,412):
            self.assertGreater(ah.delta(m+1)*ah.C(m,133),ah.delta(m)*ah.C(m+1,133))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(399),1291124939042553045670995060006824461692230425725904619775211592419393857145180419933831181859894850733745449320602298093)
        with self.assertRaises(ValueError): ah.universal_bound(398)
if __name__=="__main__": unittest.main()
