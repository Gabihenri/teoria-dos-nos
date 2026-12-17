import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_173_113set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7173",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7173Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(113,113),1-sum((112-r)*ah.C(113,r) for r in range(2,112)))
        self.assertEqual(ah.deficit(113,112),-sum((112-r)*ah.C(112,r) for r in range(2,112)))
    def test_delta_exact(self):
        expected=[
        -377292042010894738623275521171670715295202779332078759147006923924286084338814986745899634,
        -295746361191505734937806344790645426453355582145328595811164439713961938944072300686597601,
        -39233985715210497150853305860208094774189751111237875913241663871311925704331042032880336,
        543751793537224720483476326216453958347566708814874486164136236869926610412787049495916993]
        self.assertEqual([ah.delta(m) for m in range(333,337)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (333,334,335)))
        self.assertGreater(ah.delta(336),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(336,347):
            self.assertGreater(ah.delta(m+1)*ah.C(m,112),ah.delta(m)*ah.C(m+1,112))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(336),139984046381718556759736566854632197126259536962456343806790676707953925595173123407419766621792772064)
        with self.assertRaises(ValueError): ah.universal_bound(335)
if __name__=="__main__": unittest.main()
