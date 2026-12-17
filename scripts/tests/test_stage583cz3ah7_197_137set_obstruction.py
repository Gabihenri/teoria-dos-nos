import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_197_137set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7197",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7197Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(137,137),1-sum((136-r)*ah.C(137,r) for r in range(2,136)))
        self.assertEqual(ah.deficit(137,136),-sum((136-r)*ah.C(136,r) for r in range(2,136)))
    def test_delta_exact(self):
        expected=[
        -22525789182378563529829258425530052133752598214219098957158215281931546671286282200337611578125176919653863434,
        -17537202022356839598221774679849065137232684664569475393218422832287610093675659352952534268914525732491037523,
        -1975628355781777835426312851515369128122732955418354212908575623035527745715338115163107980026544172041109412,
        33330666827353281563282102873068109861544533178012782733110909381899391437755239176773354004039957232191691779]
        self.assertEqual([ah.delta(m) for m in range(405,409)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (405,406,407)))
        self.assertGreater(ah.delta(408),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(408,421):
            self.assertGreater(ah.delta(m+1)*ah.C(m,136),ah.delta(m)*ah.C(m+1,136))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(408),661055968789979913495528986247153061280598592762856527602711899101450224951578514051771924456053102162307602017625767313520)
        with self.assertRaises(ValueError): ah.universal_bound(407)
if __name__=="__main__": unittest.main()
