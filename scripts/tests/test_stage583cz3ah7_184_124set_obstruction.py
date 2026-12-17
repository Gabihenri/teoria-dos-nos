import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_184_124set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7184",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7184Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(124,124),1-sum((123-r)*ah.C(124,r) for r in range(2,123)))
        self.assertEqual(ah.deficit(124,123),-sum((123-r)*ah.C(123,r) for r in range(2,123)))
    def test_delta_exact(self):
        expected=[
        -434099304404946418201756609273764616960097463964380985187809735936458371793417074304215034654428449,
        -339116580973937163177883999178908904096872228275352370985788385650355497192554744262302803771987264,
        -41600033371494876933453495051969739193221732705454502705780021649301232330353615098281979832396895,
        633986641367543829972108531987546509548839276553536162087868131818904042796895304765335310736820242]
        self.assertEqual([ah.delta(m) for m in range(366,370)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (366,367,368)))
        self.assertGreater(ah.delta(369),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(369,382):
            self.assertGreater(ah.delta(m+1)*ah.C(m,123),ah.delta(m)*ah.C(m+1,123))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(369),1202453802375085808574720195693325778124957187120293500679362073591680078195815471476780392515912892432965799099)
        with self.assertRaises(ValueError): ah.universal_bound(368)
if __name__=="__main__": unittest.main()
