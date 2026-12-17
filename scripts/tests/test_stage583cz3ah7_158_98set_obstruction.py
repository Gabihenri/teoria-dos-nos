import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_158_98set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7158",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7158Tests(unittest.TestCase):
    def test_star_exception(self):
        counts=[0]*97; counts[0]=97
        self.assertEqual(ah.generated_98sets_upper_bound(*counts),sum(ah.C(97,r) for r in range(2,97))+1)
    def test_direct_generator(self):
        counts=[0]*96+[1]
        self.assertEqual(ah.generated_98sets_upper_bound(*counts),1)
    def test_star_leaf_choice(self):
        self.assertEqual(ah.C(96,97),0); self.assertEqual(ah.C(97,97),1)
    def test_small_grid(self):
        row=ah.audit_parameters(6,6)[0]
        self.assertEqual(row["parameter_vectors"],462)
        self.assertEqual(row["minimum_missing_1_to_98"],-5286)
        self.assertEqual(row["target_D98"],-5343)
    def test_full_audit_size(self):
        rows=ah.audit_parameters(6,7)
        self.assertEqual(sum(x["parameter_vectors"] for x in rows),2178)
        self.assertEqual([x["minimum_missing_1_to_98"] for x in rows],[-5286,-11079])
        self.assertEqual([x["target_D98"] for x in rows],[-5343,-11199])
    def test_exact_threshold_and_monotonicity(self):
        expected=[
        -170387394383356327251451717767475639689371729910469554246625226783105969401015,
        -134324320876522500808351503143843068813967647476727298256151468996217027906318,
        -20047870001941024876180054366726667406184420922299541685129577406065183942325,
        240063160803709219372322492524622752095562842620562701214767818905668749378560]
        self.assertEqual([ah.deficit(98,m)-ah.deficit(97,m) for m in range(288,292)],expected)
        for m in range(291,304):
            self.assertGreaterEqual(ah.deficit(98,m),ah.deficit(97,m))
    def test_universal_bounds_and_domain(self):
        self.assertEqual(ah.universal_upper_bound(291),3978585889333649747054778572185101447231162467978892910060656271687706967711944161802663)
        with self.assertRaises(ValueError): ah.universal_upper_bound(290)
if __name__=="__main__": unittest.main()
