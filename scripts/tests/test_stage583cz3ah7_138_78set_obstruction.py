import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_138_78set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7138",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7138Tests(unittest.TestCase):
    def test_seventy_seven_generator_star_exception(self):
        counts=[0]*77
        counts[0]=77
        self.assertEqual(ah.generated_78sets_upper_bound(*counts),
                         sum(ah.C(77,r) for r in range(2,77))+1)

    def test_direct_seventy_eighth_set_generator(self):
        counts=[0]*76+[1]
        self.assertEqual(ah.generated_78sets_upper_bound(*counts),1)

    def test_star_exception_choose_77(self):
        self.assertEqual(ah.C(7,77),0)
        self.assertEqual(ah.C(77,77),1)
        counts=[7]+[0]*76
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(78,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_78"],rows[0]["target_D78"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(78,230)-ah.deficit(77,230),
          -894164696363264571139214056301341581308651418994012457140225)
        self.assertEqual(ah.deficit(78,231)-ah.deficit(77,231),
          8456102629131833634083607001713576844021153607130693839611460)
        for m in range(231,242):
            self.assertGreaterEqual(ah.deficit(78,m),ah.deficit(77,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(231,236)],[
          3450873104544600273746005953419030391022252725319034015042302912066903,
          6901746217545303176623845540921667783758082294659221637215299663762591,
          13803492462247243633369721126372584685259578283999206933810705760657411,
          27606984986474562565922664161532674530268475317166786009825310680797131,
          55213970096909275730211772140640359380035588132670316304058419680541247])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(230)

if __name__=="__main__":
    unittest.main()
