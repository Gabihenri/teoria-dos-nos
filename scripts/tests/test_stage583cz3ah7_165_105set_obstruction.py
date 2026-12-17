import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_165_105set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7165",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7165Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(105,105),1-sum((104-r)*ah.C(105,r) for r in range(2,104)))
        self.assertEqual(ah.deficit(105,104),-sum((104-r)*ah.C(104,r) for r in range(2,104)))
    def test_delta_exact(self):
        expected=[
        -97915865417929658244709081114254788283772585941256625246275091921876262014919535818,
        -76973205047796032685969320582703295874096124684243706811392288578650549009722071825,
        -10854592642001315938660424038416506253166211964745438705662450818731730034060571000,
        139528333658268103897133954555391322960888944304435768238040972606359269799466869249]
        self.assertEqual([ah.delta(m) for m in range(309,313)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (309,310,311)))
        self.assertGreater(ah.delta(312),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(312,322):
            self.assertGreater(ah.delta(m+1)*ah.C(m,104),ah.delta(m)*ah.C(m+1,104))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(312),8343699357937177374587416682104128847671497890126388838272105655166650918682527224984896203408)
        with self.assertRaises(ValueError): ah.universal_bound(311)
if __name__=="__main__": unittest.main()
