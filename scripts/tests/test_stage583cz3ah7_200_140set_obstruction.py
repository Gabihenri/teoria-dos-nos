import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_200_140set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7200",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7200Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(140,140),1-sum((139-r)*ah.C(140,r) for r in range(2,139)))
        self.assertEqual(ah.deficit(140,139),-sum((139-r)*ah.C(139,r) for r in range(2,139)))
    def test_delta_exact(self):
        expected=[
        -6703351035643827364457882257438387686236169753849531365995003569784175678268567999225008723496143294864017587440,
        -5215133152545172561520216782944233468696894205334492076403476684476158329368865507443620844890853861444303120693,
        -576639924574025994144339917331931024156658554201457132318808038913881568086043322807083458268390093213972031194,
        9945389575837838149673707235190431110278684751589390538222677579110835233081799852324495062640675049884279307988,
        30989448576661566437309801540235155379149371363171085879305648815160268835417486202587652104458805336080781986351]
        self.assertEqual([ah.delta(m) for m in range(414,419)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (414,415,416)))
        self.assertGreater(ah.delta(417),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(417,430):
            self.assertGreater(ah.delta(m+1)*ah.C(m,139),ah.delta(m)*ah.C(m+1,139))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(417),338460656020527129713864848099592709143634059265354208734706180639103450795582379524532915723264041241267394333855217339327458)
        with self.assertRaises(ValueError): ah.universal_bound(416)
if __name__=="__main__": unittest.main()
