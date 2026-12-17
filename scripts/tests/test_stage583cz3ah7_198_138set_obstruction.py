import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_198_138set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7198",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7198Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(138,138),1-sum((137-r)*ah.C(138,r) for r in range(2,137)))
        self.assertEqual(ah.deficit(138,137),-sum((137-r)*ah.C(137,r) for r in range(2,137)))
    def test_delta_exact(self):
        expected=[
        -150377362204990554083178878516404475066696042042404999789143302408099912271276807756760758862505484737853666821,
        -117046695377637272519896775643336365205151508864392217056032393026200520833521568579987404858465527505661975450,
        -13103438184013872159197841321101297364272443419517160430882513634431291028825174819341126886292567465004681699,
        222710377901798837772385199461875118317808232575250245647258960894235213990891860690053487877309864778756846467]
        self.assertEqual([ah.delta(m) for m in range(408,412)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (408,409,410)))
        self.assertGreater(ah.delta(411),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(411,424):
            self.assertGreater(ah.delta(m+1)*ah.C(m,137),ah.delta(m)*ah.C(m+1,137))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(411),5288447750320193620584112563776358214366246585975344429528716511216215425522573679730564634567472544397307614457481224928945)
        with self.assertRaises(ValueError): ah.universal_bound(410)
if __name__=="__main__": unittest.main()
