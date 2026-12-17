import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_188_128set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7188",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7188Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(128,128),1-sum((127-r)*ah.C(128,r) for r in range(2,127)))
        self.assertEqual(ah.deficit(128,127),-sum((127-r)*ah.C(127,r) for r in range(2,127)))
    def test_delta_exact(self):
        expected=[
        -858665658122962911007277424179711947458359246653559688121680478134513858185063258135215233861944262267,
        -670039883373004528455947380556202204258368739428688500910851542882855723288510874237252734210213350522,
        -80005312590970421169951172866623390232564282921106202612112394739174350139141341075856703335719110649,
        1259440835032233114918808810986308912068426220093902921948634289346011270017353349898147850439793649352]
        self.assertEqual([ah.delta(m) for m in range(378,382)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (378,379,380)))
        self.assertGreater(ah.delta(381),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(381,394):
            self.assertGreater(ah.delta(m+1)*ah.C(m,127),ah.delta(m)*ah.C(m+1,127))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(381),4925250774539149226835826769029367926680906238248645169562556187798976947305276183959112331543980653777192171639409)
        with self.assertRaises(ValueError): ah.universal_bound(380)
if __name__=="__main__": unittest.main()
