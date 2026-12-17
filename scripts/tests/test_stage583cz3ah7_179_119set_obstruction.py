import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_179_119set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7179",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7179Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(119,119),1-sum((118-r)*ah.C(119,r) for r in range(2,118)))
        self.assertEqual(ah.deficit(119,118),-sum((118-r)*ah.C(118,r) for r in range(2,118)))
    def test_delta_exact(self):
        expected=[
        -32982194400194370902462180725358460085483659250243296253773823824293744731952404893386021522160,
        -25803788241760051087031389285631604807999242712728482169611966903375232589066917233550805289671,
        -3277554614674635053726620615331479674922373708223272582118430824477937246704985992797762067694,
        47893287748424506148329728211179276828452701847968858634459657136391579846359337093434024347459]
        self.assertEqual([ah.delta(m) for m in range(351,355)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (351,352,353)))
        self.assertGreater(ah.delta(354),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(354,367):
            self.assertGreater(ah.delta(m+1)*ah.C(m,118),ah.delta(m)*ah.C(m+1,118))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(354),36695977855454392741241527388493649820135925225051657882231075265500791180127360334009108502611875060802784)
        with self.assertRaises(ValueError): ah.universal_bound(353)
if __name__=="__main__": unittest.main()
