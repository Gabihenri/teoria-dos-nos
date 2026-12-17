import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_155_95set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7155",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7155Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*94; counts[0]=94
        self.assertEqual(ah.generated_95sets_upper_bound(*counts),sum(ah.C(94,r) for r in range(2,94))+1)
    def test_direct_generator(self):
        counts=[0]*93+[1]
        self.assertEqual(ah.generated_95sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(93,94),0); self.assertEqual(ah.C(94,94),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_95"],-5115)
        self.assertEqual(row["target_D95"],-5172)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_95"] for x in rows],[-5115,-10719])
        self.assertEqual([x["target_D95"] for x in rows],[-5172,-10839])
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(95,280)-ah.deficit(94,280),-458595613934026352728469157125720787528286514639379871208351371575764679303)
        self.assertEqual(ah.deficit(95,281)-ah.deficit(94,281),-70202465587128731391813965578515643037611546650408144356992755306785819686)
        self.assertEqual(ah.deficit(95,282)-ah.deficit(94,282),814155933268013807452869162333980158700157294206804563109992456970811787547)
        for m in range(282,295): self.assertGreaterEqual(ah.deficit(95,m),ah.deficit(94,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(282),7770675562303884518487746876463562862189156910673072699868884069398298141982966889392)
        with self.assertRaises(ValueError): ah.universal_upper_bound(281)
if __name__=="__main__": unittest.main()
