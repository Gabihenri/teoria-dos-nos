import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_178_118set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7178",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7178Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(118,118),1-sum((117-r)*ah.C(118,r) for r in range(2,117)))
        self.assertEqual(ah.deficit(118,117),-sum((117-r)*ah.C(117,r) for r in range(2,117)))
    def test_delta_exact(self):
        expected=[
        -4949442260450069373127251072384261627910279162121705078423934570145650256071577708695707850835,
        -3873420769432297769170741043526965247440042698595545111212121959959331454494353216954226357218,
        -495507575891228293506197175559779650311809695980383667503982658070879456852734130623697261905,
        7178406158434319815430791439726855277484416537514814084161856920918512142885487659835216232840]
        self.assertEqual([ah.delta(m) for m in range(348,352)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (348,349,350)))
        self.assertGreater(ah.delta(351),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(351,364):
            self.assertGreater(ah.delta(m+1)*ah.C(m,117),ah.delta(m)*ah.C(m+1,117))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(351),4586997231922168636842368080263948812052635759250080513045472789675879781182676719688267212937278793384463)
        with self.assertRaises(ValueError): ah.universal_bound(350)
if __name__=="__main__": unittest.main()
