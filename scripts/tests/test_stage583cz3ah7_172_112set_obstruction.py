import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_172_112set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7172",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7172Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(112,112),1-sum((111-r)*ah.C(112,r) for r in range(2,111)))
        self.assertEqual(ah.deficit(112,111),-sum((111-r)*ah.C(111,r) for r in range(2,111)))
    def test_delta_exact(self):
        expected=[
        -56657267593604015574930812668357240708818847249574822265527285622134412193961473080481765,
        -44426753049896128815044501228393524185994789792135713904322837711076785150437639324293860,
        -5937666509064113365272754893680732576812119736920114945197661605838788527756600237905251,
        81545680819389003685469176381025288841847197186750163335842484210324145394742686059302366]
        self.assertEqual([ah.delta(m) for m in range(330,334)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (330,331,332)))
        self.assertGreater(ah.delta(333),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(333,344):
            self.assertGreater(ah.delta(m+1)*ah.C(m,111),ah.delta(m)*ah.C(m+1,111))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(333),17498005797605014412473901233395695129626794131119554200608032092362683555346901859207122789776874027)
        with self.assertRaises(ValueError): ah.universal_bound(332)
if __name__=="__main__": unittest.main()
