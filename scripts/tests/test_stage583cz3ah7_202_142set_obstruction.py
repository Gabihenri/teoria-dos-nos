import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_202_142set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7202",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7202Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(142,142),1-sum((141-r)*ah.C(142,r) for r in range(2,141)))
        self.assertEqual(ah.deficit(142,141),-sum((141-r)*ah.C(141,r) for r in range(2,141)))
    def test_delta_exact(self):
        expected=[
        -298908051805155067371558265432224273900039644648960333281397673253773556862172194583941085259895361365734788268451,
        -232441077348441432417796458929626736559249505062208827690987054401853162846786871170104136182838653475732393372922,
        -25388194536177940038565059903367808740243755372318557767598991728000173352283127834309551063229246503849489282801,
        444240829400466570806354994225427417308543763735930017542914915314323486804396304797989244109216991446643518399052,
        1383498877273755592496195102483017869406118801952427168163942729398970807117755170062586834454109467347629533762757,
        3137823374039519522756697074841719708336176226483936428951772153283131199761658971994152359374520004321833658891154]
        self.assertEqual([ah.delta(m) for m in range(420,426)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (420,421,422)))
        self.assertGreater(ah.delta(423),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(423,436):
            self.assertGreater(ah.delta(m+1)*ah.C(m,141),ah.delta(m)*ah.C(m+1,141))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(423),21661481985315286355026759724072403759650789790341192624011874806906497509397802155557128126663952807185953511878922626924866663)
        with self.assertRaises(ValueError): ah.universal_bound(422)
if __name__=="__main__": unittest.main()
