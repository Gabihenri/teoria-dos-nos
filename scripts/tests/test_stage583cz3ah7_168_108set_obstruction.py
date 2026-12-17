import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_168_108set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7168",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7168Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(108,108),1-sum((107-r)*ah.C(108,r) for r in range(2,107)))
        self.assertEqual(ah.deficit(108,107),-sum((107-r)*ah.C(107,r) for r in range(2,107)))
    def test_delta_exact(self):
        expected=[
        -28847711825382979914666280268745951769373107463153415340471182688940347378230577696237,
        -22652310164386674892936643507357451457224684992205496857133905833245321104537662339492,
        -3120645981018663390740088778439845503108358478832406960324798101439003737514591532123,
        41289946739658094508810750033289387767125267837353311999286193729574542915461783861834]
        self.assertEqual([ah.delta(m) for m in range(318,322)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (318,319,320)))
        self.assertGreater(ah.delta(321),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(321,331):
            self.assertGreater(ah.delta(m+1)*ah.C(m,107),ah.delta(m)*ah.C(m+1,107))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(321),4271974071507911044821046429529914729912345575880711182659015670889686054707307700131862879867511)
        with self.assertRaises(ValueError): ah.universal_bound(320)
if __name__=="__main__": unittest.main()
