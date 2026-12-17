import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_139_79set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7139",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7139Tests(unittest.TestCase):
    def test_seventy_eight_generator_star_exception(self):
        counts=[0]*78
        counts[0]=78
        self.assertEqual(ah.generated_79sets_upper_bound(*counts),
                         sum(ah.C(78,r) for r in range(2,78))+1)

    def test_direct_seventy_ninth_set_generator(self):
        counts=[0]*77+[1]
        self.assertEqual(ah.generated_79sets_upper_bound(*counts),1)

    def test_star_exception_choose_78(self):
        self.assertEqual(ah.C(7,78),0)
        self.assertEqual(ah.C(78,78),1)
        counts=[7]+[0]*77
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(79,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_79"],rows[0]["target_D79"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(79,233)-ah.deficit(78,233),
          -5856554023835437736662821929611206067350419396873780827516814)
        self.assertEqual(ah.deficit(79,234)-ah.deficit(78,234),
          56123521275347784172124683230138112681817952745330118331947787)
        for m in range(234,245):
            self.assertGreaterEqual(ah.deficit(79,m),ah.deficit(78,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(234,239)],[
          27606984930351041290574879989407991300130362635348833264495192348849344,
          55213969916825603856497544150940665830398837952515619274320503029664259,
          110427940013734879586709316291581025210434426085185935578378922710223366,
          220855880438406554802724110908678720532880324925209660157900095272984929,
          441711761698686700864059178468390781289783595360094898318084690251028156])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(233)

if __name__=="__main__":
    unittest.main()
