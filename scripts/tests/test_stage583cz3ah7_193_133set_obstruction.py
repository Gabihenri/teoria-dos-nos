import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_193_133set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7193",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7193Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(133,133),1-sum((132-r)*ah.C(133,r) for r in range(2,132)))
        self.assertEqual(ah.deficit(133,132),-sum((132-r)*ah.C(132,r) for r in range(2,132)))
    def test_delta_exact(self):
        expected=[
        -11350921825816952502170239172302336148235972881764035706974842170395450492931466253592280755644567036172948,
        -8845849259451895604034039638252885611217552255932097897563045649867913468915936829358243419997738426307119,
        -1022196868461923410447508741230644645365696750054078038007509179968935085382663591346809502686133693715600,
        16732563920655633540493172711741205950549260680257803564845741917556204777098089100417662025722382463609615]
        self.assertEqual([ah.delta(m) for m in range(393,397)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (393,394,395)))
        self.assertGreater(ah.delta(396),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(396,409):
            self.assertGreater(ah.delta(m+1)*ah.C(m,132),ah.delta(m)*ah.C(m+1,132))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(396),161390617380296856866857974360009170991764166958638197580909071482773485164296675233082322985950835610389378600726154856)
        with self.assertRaises(ValueError): ah.universal_bound(395)
if __name__=="__main__": unittest.main()
