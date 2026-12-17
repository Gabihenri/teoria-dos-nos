import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_144_84set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7144",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7144Tests(unittest.TestCase):
    def test_eighty_three_generator_star_exception(self):
        counts=[0]*83
        counts[0]=83
        self.assertEqual(ah.generated_84sets_upper_bound(*counts),
                         sum(ah.C(83,r) for r in range(2,83))+1)

    def test_direct_eighty_fourth_set_generator(self):
        counts=[0]*82+[1]
        self.assertEqual(ah.generated_84sets_upper_bound(*counts),1)

    def test_star_exception_choose_83(self):
        self.assertEqual(ah.C(7,83),0)
        self.assertEqual(ah.C(83,83),1)
        counts=[7]+[0]*82
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(84,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(6,6)
        self.assertEqual(rows[0]["parameter_vectors"],462)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_84"],rows[0]["target_D84"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(84,248)-ah.deficit(83,248),
          -70966197500264675110564691354783403293227265462686158410120980784)
        self.assertEqual(ah.deficit(84,249)-ah.deficit(83,249),
          724773587435221460967413601782349794190073438729093974297956681586)
        for m in range(249,260):
            self.assertGreaterEqual(ah.deficit(84,m),ah.deficit(83,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(249,254)],[
          904625691276338384224680286203504897656649281862453873155311227021779879072,
          1809251383277450355884582033374423397095648357914981185039716428341516459899,
          3618502768871153869075357799872216982247912904986637217192087096397144946373,
          7237005543023546075544353673168227472713786182879833686734083189526554826227,
          14474011096609568825875983493184041961863493111572785878167984372517639498915])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(248)

if __name__=="__main__":
    unittest.main()
