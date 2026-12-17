import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_145_85set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7145",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7145Tests(unittest.TestCase):
    def test_eighty_four_generator_star_exception(self):
        counts=[0]*84
        counts[0]=84
        self.assertEqual(ah.generated_85sets_upper_bound(*counts),
                         sum(ah.C(84,r) for r in range(2,84))+1)

    def test_direct_eighty_fifth_set_generator(self):
        counts=[0]*83+[1]
        self.assertEqual(ah.generated_85sets_upper_bound(*counts),1)

    def test_star_exception_choose_84(self):
        self.assertEqual(ah.C(7,84),0)
        self.assertEqual(ah.C(84,84),1)
        counts=[7]+[0]*83
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(85,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(6,6)
        self.assertEqual(rows[0]["parameter_vectors"],462)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_85"],rows[0]["target_D85"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(85,251)-ah.deficit(84,251),
          -465764170303793776038806591486277038019167774330375585972944478200)
        self.assertEqual(ah.deficit(85,252)-ah.deficit(84,252),
          4815474167089844297384986916731683334887391478019533410759320434699)
        for m in range(252,263):
            self.assertGreaterEqual(ah.deficit(85,m),ah.deficit(84,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(252,257)],[
          7237005538208071908454509375783240555982102847992442208714549778767234391528,
          14474011081231617983998863048951468028695889030872275895448632968293789238419,
          28948022177841186809874846542135509990559382142445061773616617340811428758080,
          57896044390740025701277455445854622951670457845593536819624931571207889347702,
          115792088851595355565610435614876451844444302812593900184033256921585842337488])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(251)

if __name__=="__main__":
    unittest.main()
