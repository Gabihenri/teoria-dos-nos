import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_150_90set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7150",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7150Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*89; counts[0]=89
        self.assertEqual(ah.generated_90sets_upper_bound(*counts),sum(ah.C(89,r) for r in range(2,89))+1)
    def test_direct_generator(self):
        counts=[0]*88+[1]
        self.assertEqual(ah.generated_90sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(88,89),0); self.assertEqual(ah.C(89,89),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertGreaterEqual(row["minimum_missing_1_to_90"],row["target_D90"])
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(90,266)-ah.deficit(89,266),-5698074835146823695914032963768218288942873944887748407747430266993109)
        self.assertEqual(ah.deficit(90,267)-ah.deficit(89,267),62497913157858817822293903886139796100009149059755732367313928436675196)
        for m in range(267,279): self.assertGreaterEqual(ah.deficit(90,m),ah.deficit(89,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(267),237142198250894907899406068361443901508125500879316094057799523758684795740154879)
        with self.assertRaises(ValueError): ah.universal_upper_bound(266)
if __name__=="__main__": unittest.main()
