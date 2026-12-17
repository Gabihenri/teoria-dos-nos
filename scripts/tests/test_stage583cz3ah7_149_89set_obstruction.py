import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_149_89set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7149",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7149Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*88; counts[0]=88
        self.assertEqual(ah.generated_89sets_upper_bound(*counts),sum(ah.C(88,r) for r in range(2,88))+1)
    def test_direct_generator(self):
        counts=[0]*87+[1]
        self.assertEqual(ah.generated_89sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(87,88),0); self.assertEqual(ah.C(88,88),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_89"],row["target_D89"])
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(89,263)-ah.deficit(88,263),-866882340166547579936239374372534511539755927747879549754984271715128)
        self.assertEqual(ah.deficit(89,264)-ah.deficit(88,264),9399090295336917332310459532163451207297049438361832813122026617137321)
        for m in range(264,276): self.assertGreaterEqual(ah.deficit(89,m),ah.deficit(88,m))
    def test_invalid_domain(self):
        with self.assertRaises(ValueError): ah.universal_upper_bound(263)
if __name__=="__main__": unittest.main()
