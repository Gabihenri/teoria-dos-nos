import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_204_144set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7204",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7204Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(144,144),1-sum((143-r)*ah.C(144,r) for r in range(2,143)))
        self.assertEqual(ah.deficit(144,143),-sum((143-r)*ah.C(143,r) for r in range(2,143)))
    def test_delta_exact(self):
        expected=[
        -13332622277944333068640915060890496588384978995907104635954217313975631549590266837020701065741632080657796542403567,
        -10363287871489843887809277967790952704181310065934544142354557870826269300737155226129933622129192517985336245543310,
        -1118306716956315661464246725007969403305288682994110790851354121110644652360725671250861459767712946669208630901597,
        19848489574345272005645307450314704904348732792218332016642349583020633353753849410845262542996173196716915717563148,
        61782082156948447339864415800960053519656775742643217631629756991283189365982999575037510548523945483489164414492637,
        140108753675483825744688299175338533512680282091608417924040654862103010688663524104672937035878182968239292559172494]
        self.assertEqual([ah.delta(m) for m in range(426,432)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (426,427,428)))
        self.assertGreater(ah.delta(429),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(429,442):
            self.assertGreater(ah.delta(m+1)*ah.C(m,143),ah.delta(m)*ah.C(m+1,143))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(429),1386334847060247511928682338931952464436542398063235631303571632464218910263493989334699619281080915859948822529328089080268028133)
        with self.assertRaises(ValueError): ah.universal_bound(428)
if __name__=="__main__": unittest.main()
