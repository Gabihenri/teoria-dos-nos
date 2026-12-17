import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_166_106set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7166",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7166Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(106,106),1-sum((105-r)*ah.C(106,r) for r in range(2,105)))
        self.assertEqual(ah.deficit(106,105),-sum((105-r)*ah.C(105,r) for r in range(2,105)))
    def test_delta_exact(self):
        expected=[
        -651448174360418524430380171564954473670763050805393059475829353872771103135870545951,
        -511919840702150420533246217009563150709874106500957291237788381266411833336403677014,
        -71625654443343476964523505266556169320874849658159109112340561809870563869881927581,
        929697989435348736243267260860333910684971243590162231426238136046552918719991828744]
        self.assertEqual([ah.delta(m) for m in range(312,316)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (312,313,314)))
        self.assertGreater(ah.delta(315),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(315,325):
            self.assertGreater(ah.delta(m+1)*ah.C(m,105),ah.delta(m)*ah.C(m+1,105))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(315),66749594865007746358293363236523535528346118544953539846738343787648607440608607981879962754823)
        with self.assertRaises(ValueError): ah.universal_bound(314)
if __name__=="__main__": unittest.main()
