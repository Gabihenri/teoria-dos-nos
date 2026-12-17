import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_135_75set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7135",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7135Tests(unittest.TestCase):
    def test_seventy_four_generator_star_exception(self):
        counts=[0]*74; counts[0]=74
        self.assertEqual(ah.generated_75sets_upper_bound(*counts),
                         sum(ah.C(74,r) for r in range(2,74))+1)
    def test_direct_seventy_fifth_set_generator(self):
        counts=[0]*73+[1]
        self.assertEqual(ah.generated_75sets_upper_bound(*counts),1)
    def test_star_exception_choose_74(self):
        self.assertEqual(ah.C(7,74),0); self.assertEqual(ah.C(74,74),1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*([7]+[0]*73)),ah.deficit(75,7))
    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_75"],rows[0]["target_D75"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(75,221)-ah.deficit(74,221),
          -3189534586437644885103788609523013787782122533911028275376)
        self.assertEqual(ah.deficit(75,222)-ah.deficit(74,222),
          28956913915612194398043616656878464258666824836483236382721)
        for m in range(222,233):
            self.assertGreaterEqual(ah.deficit(75,m),ah.deficit(74,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(222,227)],[
          6739986430762100552281032274074550563706265809758075610859810151772,
          13479972890481115020174258946192717784290995878182976058202856702249,
          26959945874212040960060390856723862758263412107930671693677479119468,
          53919891961366402513681134922393090749349939009707321430019564566138,
          107839784348617446214482976262676911964346107607106598945368341770400])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(221)
if __name__=="__main__": unittest.main()
