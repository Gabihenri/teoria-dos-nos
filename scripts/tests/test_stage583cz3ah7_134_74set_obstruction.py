import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_134_74set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7134",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7134Tests(unittest.TestCase):
    def test_seventy_three_generator_star_exception(self):
        counts=[0]*73; counts[0]=73
        self.assertEqual(ah.generated_74sets_upper_bound(*counts),
                         sum(ah.C(73,r) for r in range(2,73))+1)
    def test_direct_seventy_fourth_set_generator(self):
        counts=[0]*72+[1]
        self.assertEqual(ah.generated_74sets_upper_bound(*counts),1)
    def test_star_exception_choose_73(self):
        self.assertEqual(ah.C(7,73),0); self.assertEqual(ah.C(73,73),1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*([7]+[0]*72)),ah.deficit(74,7))
    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_74"],rows[0]["target_D74"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(74,218)-ah.deficit(73,218),
          -487722220843572677906808854878174959788958366168689278459)
        self.assertEqual(ah.deficit(74,219)-ah.deficit(73,219),
          4366379410644878680316499011511544259393666233451266096559)
        for m in range(219,230):
            self.assertGreaterEqual(ah.deficit(74,m),ah.deficit(73,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(219,224)],[
          842498297744735372002538734272317052444388698610432159720170460953,
          1684996599855850154649956148861133116400321656614530552891607034014,
          3369993213786282982921693694485380977091626010987976538474390930242,
          6739986459719014467893226672118167220584730068424900447343046534493,
          13479972983730925939886131910531144973972416229747695635474622401163])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(218)
if __name__=="__main__": unittest.main()
