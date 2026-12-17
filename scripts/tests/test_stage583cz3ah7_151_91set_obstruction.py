import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_151_91set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7151",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7151Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*90; counts[0]=90
        self.assertEqual(ah.generated_91sets_upper_bound(*counts),sum(ah.C(90,r) for r in range(2,90))+1)
    def test_direct_generator(self):
        counts=[0]*89+[1]
        self.assertEqual(ah.generated_91sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(89,90),0); self.assertEqual(ah.C(90,90),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_91"],row["target_D91"])
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(91,269)-ah.deficit(90,269),-37464371996762230752573585708642863599686409476735918121011443347961938)
        self.assertEqual(ah.deficit(91,270)-ah.deficit(90,270),415632749413728978443574147983004066484843423070495753012724293714746415)
        for m in range(270,283): self.assertGreaterEqual(ah.deficit(91,m),ah.deficit(90,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(270),1897137586692395066111186250650719968490117704790078148316240425494618814704088584)
        with self.assertRaises(ValueError): ah.universal_upper_bound(269)
if __name__=="__main__": unittest.main()
