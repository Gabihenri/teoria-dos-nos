import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_186_126set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7186",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7186Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(126,126),1-sum((125-r)*ah.C(126,r) for r in range(2,125)))
        self.assertEqual(ah.deficit(126,125),-sum((125-r)*ah.C(125,r) for r in range(2,125)))
    def test_delta_exact(self):
        expected=[
        -19302892455376317429631805954915598366903095244469987129377620523775755491083889050115734050821642059,
        -15070833670403135752565856118487863566424936417814151760802345936313541700194706195848840006105070730,
        -1823806654837358063846993171907781095968557453273684838583950335556881651434716197069550077901258825,
        28252627342591469495921932121050136054429186156707532092259079253176162763724110909448010071400862232]
        self.assertEqual([ah.delta(m) for m in range(372,376)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (372,373,374)))
        self.assertGreater(ah.delta(375),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(375,388):
            self.assertGreater(ah.delta(m+1)*ah.C(m,125),ah.delta(m)*ah.C(m+1,125))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(375),76957043352104991379627830437612121566557893125631755841677299950344431543010879268989149254438407101212787846943)
        with self.assertRaises(ValueError): ah.universal_bound(374)
if __name__=="__main__": unittest.main()
