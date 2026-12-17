import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_137_77set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7137",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7137Tests(unittest.TestCase):
    def test_seventy_six_generator_star_exception(self):
        counts=[0]*76
        counts[0]=76
        self.assertEqual(ah.generated_77sets_upper_bound(*counts),
                         sum(ah.C(76,r) for r in range(2,76))+1)

    def test_direct_seventy_seventh_set_generator(self):
        counts=[0]*75+[1]
        self.assertEqual(ah.generated_77sets_upper_bound(*counts),1)

    def test_star_exception_choose_76(self):
        self.assertEqual(ah.C(7,76),0)
        self.assertEqual(ah.C(76,76),1)
        counts=[7]+[0]*75
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(77,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_77"],rows[0]["target_D77"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(77,227)-ah.deficit(76,227),
          -136569620324066534540041010447109944689334288523912400907684)
        self.assertEqual(ah.deficit(77,228)-ah.deficit(76,228),
          1274320435940155031332607391854976325028309958691011849142557)
        for m in range(228,239):
            self.assertGreaterEqual(ah.deficit(77,m),ah.deficit(76,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(228,233)],[
          431359136295119092085615616349197296797838514371243231880315294968968,
          862718273864558620111386264031001985450653353770796422451642439097365,
          1725436551825217788691370691139908167360455572005191298024145227454714,
          3450873113000702902877839587502637392735829569340187622172996751678363,
          6901746244701940456745875585450916901501495989339985296595406096877420])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(227)

if __name__=="__main__":
    unittest.main()
