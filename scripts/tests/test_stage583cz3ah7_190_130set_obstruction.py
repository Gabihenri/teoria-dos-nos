import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_190_130set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7190",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7190Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(130,130),1-sum((129-r)*ah.C(130,r) for r in range(2,129)))
        self.assertEqual(ah.deficit(130,129),-sum((129-r)*ah.C(129,r) for r in range(2,129)))
    def test_delta_exact(self):
        expected=[
        -38211046374009370071051140917181603382352844691918019296737598408521309191937133385176221503834145460297,
        -29801190641182036506743792768872575140600624117727671061571066525785415998309382630166648804761780808850,
        -3511608435076163952196903380826734108449841587168712436319976294902010376486014029172263959151666639431,
        56160747095956036582935580337287704864857251552039926467185006091346266636243658639792122827932711842621]
        self.assertEqual([ah.delta(m) for m in range(384,388)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (384,385,386)))
        self.assertGreater(ah.delta(387),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(387,400):
            self.assertGreater(ah.delta(m+1)*ah.C(m,129),ah.delta(m)*ah.C(m+1,129))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(387),315216049570702836210107495651315509904511265463733543778841583329680497229935325552747434229316103075722458925868341)
        with self.assertRaises(ValueError): ah.universal_bound(386)
if __name__=="__main__": unittest.main()
