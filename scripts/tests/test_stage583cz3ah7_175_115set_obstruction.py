import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_175_115set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7175",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7175Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(115,115),1-sum((114-r)*ah.C(115,r) for r in range(2,114)))
        self.assertEqual(ah.deficit(115,114),-sum((114-r)*ah.C(114,r) for r in range(2,114)))
    def test_delta_exact(self):
        expected=[
        -16737018232601901380878734696101742320242586823109733022872744683089934567982692707250546812,
        -13110889264670556473732352704341812099207196656823312901664063303826549689795946548889998483,
        -1713919951708179361876954350726212998292226317559220249389419134378307833759648091380802746,
        24183987546934402353400572942039238824698561502543911793819507265560688023434874127311495527]
        self.assertEqual([ah.delta(m) for m in range(339,343)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (339,340,341)))
        self.assertGreater(ah.delta(342),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(342,355):
            self.assertGreater(ah.delta(m+1)*ah.C(m,114),ah.delta(m)*ah.C(m+1,114))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(342),8958978968515829967735036675019804316503793707133284339398205295424773703401516688474910090669016872312)
        with self.assertRaises(ValueError): ah.universal_bound(341)
if __name__=="__main__": unittest.main()
