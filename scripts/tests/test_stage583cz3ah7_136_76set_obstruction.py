import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_136_76set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7136",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7136Tests(unittest.TestCase):
    def test_seventy_five_generator_star_exception(self):
        counts=[0]*75; counts[0]=75
        self.assertEqual(ah.generated_76sets_upper_bound(*counts),
                         sum(ah.C(75,r) for r in range(2,75))+1)
    def test_direct_seventy_sixth_set_generator(self):
        counts=[0]*74+[1]
        self.assertEqual(ah.generated_76sets_upper_bound(*counts),1)
    def test_star_exception_choose_75(self):
        self.assertEqual(ah.C(7,75),0); self.assertEqual(ah.C(75,75),1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*([7]+[0]*74)),ah.deficit(76,7))
    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_76"],rows[0]["target_D76"])
    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(76,224)-ah.deficit(75,224),
          -20866805232489648006060414945141414008279207915458582397494)
        self.assertEqual(ah.deficit(76,225)-ah.deficit(75,225),
          192075515361070705202884950287681700785566770127206023913356)
        for m in range(225,236):
            self.assertGreaterEqual(ah.deficit(76,m),ah.deficit(75,m))
    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(225,230)],[
          53919891769290887152610429719508140461668238224140551302813540652782,
          107839783730657289666291564641901231211018177233847872732833105235345,
          215679568079274735880774540904578143175364284840954471678201447022243,
          431359137569439528025770647681804688652814839399553190571327144111525,
          862718277960659168579984427108906181909802218234394875572502788340403])
    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(224)
if __name__=="__main__": unittest.main()
