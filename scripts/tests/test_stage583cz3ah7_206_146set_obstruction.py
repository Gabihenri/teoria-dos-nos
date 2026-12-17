import importlib.util, pathlib, unittest
PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_206_146set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7206",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)
class AH7206Tests(unittest.TestCase):
    def test_deficit_formula_boundaries(self):
        self.assertEqual(ah.deficit(146,146),1-sum((145-r)*ah.C(146,r) for r in range(2,145)))
        self.assertEqual(ah.deficit(146,145),-sum((145-r)*ah.C(145,r) for r in range(2,145)))
    def test_delta_exact(self):
        expected=[
        -594870135661060077221798852840839325153889138020928852419172026419893609889965025367015070543924007464936105732522653,
        -462184725168933128263405644644852088680688454347879765401366683297348727271326941063152681361185348822460459256472538,
        -49281807325838527815635838098187785182127206491613842535480030450597823275361808549944418106690324243506227662078299,
        887045478083323033280450155508948255429329594170576541679873713890861204582506728744766829781096727091397516551127663,
        2759700048901646155472622142723220336652243195494957310110581202573779260298243803334189325556670829761205004977539586,
        6257760174147725367243372667961081889878374066452214693869553342964288395328598312490148187837726772498675899538625346]
        self.assertEqual([ah.delta(m) for m in range(432,438)],expected)
    def test_first_positive_threshold(self):
        self.assertTrue(all(ah.delta(m)<0 for m in (432,433,434)))
        self.assertGreater(ah.delta(435),0)
    def test_exact_normalized_monotonicity(self):
        for m in range(435,448):
            self.assertGreater(ah.delta(m+1)*ah.C(m,145),ah.delta(m)*ah.C(m+1,145))
    def test_conditional_bound(self):
        self.assertEqual(ah.universal_bound(435),88725430211858929644447007306045411313441749183174721960514062572500237245364683252904253533092724558491048653749605895516171571153)
        with self.assertRaises(ValueError): ah.universal_bound(434)
if __name__=="__main__": unittest.main()
