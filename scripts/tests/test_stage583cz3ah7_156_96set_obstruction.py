import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_156_96set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7156",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7156Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*95; counts[0]=95
        self.assertEqual(ah.generated_96sets_upper_bound(*counts),sum(ah.C(95,r) for r in range(2,95))+1)
    def test_direct_generator(self):
        counts=[0]*94+[1]
        self.assertEqual(ah.generated_96sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(94,95),0); self.assertEqual(ah.C(95,95),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_96"],-5172)
        self.assertEqual(row["target_D96"],-5229)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_96"] for x in rows],[-5172,-10839])
        self.assertEqual([x["target_D96"] for x in rows],[-5229,-10959])
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(96,282)-ah.deficit(95,282),-3859214965563939286413314524549096706345975852965922523944899675994398741453)
        self.assertEqual(ah.deficit(96,283)-ah.deficit(95,283),-3045059032295925478960445362215116547645818558759117960834907219023586954188)
        self.assertEqual(ah.deficit(96,284)-ah.deficit(95,284),-462186301317626593818209944056144785470123582837887982790944337497579952459)
        self.assertEqual(ah.deficit(96,285)-ah.deficit(95,285),5418217162324586968733267975483905190922093484519536790932393501814699950198)
        for m in range(285,298): self.assertGreaterEqual(ah.deficit(96,m),ah.deficit(95,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(285),62165404507315631644248254605622660327223264230006724310458638746505225064296576404067)
        with self.assertRaises(ValueError): ah.universal_upper_bound(284)
if __name__=="__main__": unittest.main()
