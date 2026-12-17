import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_154_94set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7154",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7154Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*93; counts[0]=93
        self.assertEqual(ah.generated_94sets_upper_bound(*counts),sum(ah.C(93,r) for r in range(2,93))+1)
    def test_direct_generator(self):
        counts=[0]*92+[1]
        self.assertEqual(ah.generated_94sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(92,93),0); self.assertEqual(ah.C(93,93),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_94"],-5058)
        self.assertEqual(row["target_D94"],-5115)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_94"] for x in rows],[-5058,-10599])
        self.assertEqual([x["target_D94"] for x in rows],[-5115,-10719])
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(94,278)-ah.deficit(93,278),-10665908114196725294657826832745093620815196640739302861721661350501672617)
        self.assertEqual(ah.deficit(94,279)-ah.deficit(93,279),122353777372834723582446512627238319083014858235831040375971764522658504888)
        for m in range(279,292): self.assertGreaterEqual(ah.deficit(94,m),ah.deficit(93,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(279),971334445120935080839435501008581557875909712790256473037151038729337637005948643999)
        with self.assertRaises(ValueError): ah.universal_upper_bound(278)
if __name__=="__main__": unittest.main()
