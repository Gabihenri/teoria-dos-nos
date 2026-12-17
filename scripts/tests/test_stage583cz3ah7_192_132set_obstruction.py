import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_192_132set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7192",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7192Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(132,132),1-sum((131-r)*ah.C(132,r) for r in range(2,131)))
        self.assertEqual(ah.deficit(132,131),-sum((131-r)*ah.C(131,r) for r in range(2,131)))
    def test_delta_exact(self):
        expected=[
        -1701029621332227004229728731846579741443697043736540884623627375753817822395495901848574529691709636852014,
        -1325961384548229357275755875332403821290506775037544204481460596004702425773164363216474632712991121762443,
        -154217345947400749588966147436944677398296814191103215660073454158183655743342482654660955185559451496624,
        2505072566365056898136199534049450537018420625831937809411796520527537024015529424234037335646828609866222]
        self.assertEqual([ah.delta(m) for m in range(390,394)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (390,391,392)))
        self.assertGreater(ah.delta(393),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(393,406):
            self.assertGreater(ah.delta(m+1)*ah.C(m,131),ah.delta(m)*ah.C(m+1,131))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(393),20173827172533770884367759033077375702886586753739131811330491701722339924511849774141726457273316222963685242890929344)
        with self.assertRaises(ValueError): ah.universal_bound(392)
if __name__=="__main__": unittest.main()
