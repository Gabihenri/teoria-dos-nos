import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_152_92set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7152",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7152Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*91; counts[0]=91
        self.assertEqual(ah.generated_92sets_upper_bound(*counts),sum(ah.C(91,r) for r in range(2,91))+1)
    def test_direct_generator(self):
        counts=[0]*90+[1]
        self.assertEqual(ah.generated_92sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(90,91),0); self.assertEqual(ah.C(91,91),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_92"],row["target_D92"])
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(92,272)-ah.deficit(91,272),-246393074516787689504423324864763583397032988637369128744749461956450591)
        self.assertEqual(ah.deficit(92,273)-ah.deficit(91,273),2764504458884584502581966396358104463525200263903861815097510819279929586)
        for m in range(273,286): self.assertGreaterEqual(ah.deficit(92,m),ah.deficit(91,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(273),15177100698091738585530616402156218895450317340964838043779193735312988690128638107)
        with self.assertRaises(ValueError): ah.universal_upper_bound(272)
if __name__=="__main__": unittest.main()
