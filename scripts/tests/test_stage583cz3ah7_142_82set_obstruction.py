import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_142_82set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7142",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7142Tests(unittest.TestCase):
    def test_eighty_one_generator_star_exception(self):
        counts=[0]*81
        counts[0]=81
        self.assertEqual(ah.generated_82sets_upper_bound(*counts),
                         sum(ah.C(81,r) for r in range(2,81))+1)

    def test_direct_eighty_second_set_generator(self):
        counts=[0]*80+[1]
        self.assertEqual(ah.generated_82sets_upper_bound(*counts),1)

    def test_star_exception_choose_81(self):
        self.assertEqual(ah.C(7,81),0)
        self.assertEqual(ah.C(81,81),1)
        counts=[7]+[0]*80
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(82,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(6,6)
        self.assertEqual(rows[0]["parameter_vectors"],462)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_82"],rows[0]["target_D82"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(82,242)-ah.deficit(81,242),
          -1649092284411449773943045770520749855955990014454071421643573719)
        self.assertEqual(ah.deficit(82,243)-ah.deficit(81,243),
          16426663123788505296996899365184505943772524103938723179402779541)
        for m in range(243,254):
            self.assertGreaterEqual(ah.deficit(82,m),ah.deficit(81,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(243,248)],[
          14134776384650599599338948316556640714439132842569760494193064457211447765,
          28269552785727862322466401930110180794062771628912045092324852093825694268,
          56539105624033898585121219299097151224720560801053642525374016569146893872,
          113078211367987527986193449789295887186186817363373196506474680323175399349,
          226156422975814517604288921960794943845865026249278215924402655016114002387])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(242)

if __name__=="__main__":
    unittest.main()
