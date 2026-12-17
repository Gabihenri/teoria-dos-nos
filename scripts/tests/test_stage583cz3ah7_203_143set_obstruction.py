import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_203_143set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7203",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7203Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(143,143),1-sum((142-r)*ah.C(143,r) for r in range(2,142)))
        self.assertEqual(ah.deficit(143,142),-sum((142-r)*ah.C(142,r) for r in range(2,142)))
    def test_delta_exact(self):
        expected=[
        -1996228674259252505227610078450621110847169862199733121058970354847063244830698835963960994325406900443646414191008,
        -1551987844858785934421255084225193693538626098463803103516055439532739758026302531165971750216189908997002895792379,
        -168488967585030341925059981742175824132507296511375935352112710133768950908547361103384915762080441649373362030046,
        2969334406454489180831637093099543884203668929972560493599659443149362248853111610890767443612439562672460296860683,
        9244981154533528226345031242782983300876021382940433351503203749715624648376429554879072162361479571316127614642140,
        20966796291301587667109554175322674307654021475212442807493703704131278006114575082096124002763886143386124348465173]
        self.assertEqual([ah.delta(m) for m in range(423,429)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (423,424,425)))
        self.assertGreater(ah.delta(426),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(426,439):
            self.assertGreater(ah.delta(m+1)*ah.C(m,142),ah.delta(m)*ah.C(m+1,142))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(426),173291855882527003290253812200389372947369928243961719912050358405593831733012606248969386656232042973048735262373512221902497632)
        with self.assertRaises(ValueError): ah.universal_bound(425)
if __name__=="__main__": unittest.main()
