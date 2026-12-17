import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_153_93set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7153",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7153Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*92; counts[0]=92
        self.assertEqual(ah.generated_93sets_upper_bound(*counts),sum(ah.C(92,r) for r in range(2,92))+1)
    def test_direct_generator(self):
        counts=[0]*91+[1]
        self.assertEqual(ah.generated_93sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(91,92),0); self.assertEqual(ah.C(92,92),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_93"],-5001)
        self.assertEqual(row["target_D93"],-5058)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_93"] for x in rows],[-5001,-10479])
    def test_exact_threshold_and_monotonicity(self):
        self.assertEqual(ah.deficit(93,275)-ah.deficit(92,275),-1620898294207617657799815303639868706926880442305555172690575293157753836)
        self.assertEqual(ah.deficit(93,276)-ah.deficit(92,276),18390218862548394781162907998634509311384799953817191740766494764431876053)
        for m in range(276,289): self.assertGreaterEqual(ah.deficit(93,m),ah.deficit(92,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(276),121416805614985423865365544658886923730282506403485719386127199721148590854812127624)
        with self.assertRaises(ValueError): ah.universal_upper_bound(275)
if __name__=="__main__": unittest.main()
