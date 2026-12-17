import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_181_121set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7181",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7181Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(121,121),1-sum((120-r)*ah.C(121,r) for r in range(2,120)))
        self.assertEqual(ah.deficit(121,120),-sum((120-r)*ah.C(120,r) for r in range(2,120)))
    def test_delta_exact(self):
        expected=[
        -1465099283577696157490380767870841361650563426087121322680627162944821444905812428519200247123610,
        -1145533546415611891336603434979001403826080288450741605509124005321388839841820247753253063075577,
        -143470193924193894724942668031818228250255804420765993313835725723668604425858814417152242589912,
        2132475783828255714023211468826008723432387386934338770137654940663416425094548972141881845987017]
        self.assertEqual([ah.delta(m) for m in range(357,361)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (357,358,359)))
        self.assertGreater(ah.delta(360),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(360,373):
            self.assertGreater(ah.delta(m+1)*ah.C(m,120),ah.delta(m)*ah.C(m+1,120))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(360),2348542582756616804618577329422343907211864361518289174176799052334548738027768210932595940654710433921059376)
        with self.assertRaises(ValueError): ah.universal_bound(359)
if __name__=="__main__": unittest.main()
