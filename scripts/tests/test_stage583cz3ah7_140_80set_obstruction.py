import importlib.util, pathlib, unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_140_80set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7140",PATH)
ah=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(ah)

class AH7140Tests(unittest.TestCase):
    def test_seventy_nine_generator_star_exception(self):
        counts=[0]*79
        counts[0]=79
        self.assertEqual(ah.generated_80sets_upper_bound(*counts),
                         sum(ah.C(79,r) for r in range(2,79))+1)

    def test_direct_eightieth_set_generator(self):
        counts=[0]*78+[1]
        self.assertEqual(ah.generated_80sets_upper_bound(*counts),1)

    def test_star_exception_choose_79(self):
        self.assertEqual(ah.C(7,79),0)
        self.assertEqual(ah.C(79,79),1)
        counts=[7]+[0]*78
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7,*counts),ah.deficit(80,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_80"],rows[0]["target_D80"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(80,236)-ah.deficit(79,236),
          -38372853525306169437621284550719582936738506232605536621763441)
        self.assertEqual(ah.deficit(80,237)-ah.deficit(79,237),
          372563942103999308887895385561291889818099282768536713230756584)
        for m in range(237,248):
            self.assertGreaterEqual(ah.deficit(80,m),ah.deficit(79,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(237,242)],[
          220855880065842612698724802020783334971588435107110377389363382042228345,
          441711760504249167501448912929462055504468760032320037547263477315231523,
          883423522202935868365508091397852836794252355392414935865348167566278005,
          1766847047131022578609688198677421091227467687272439839390678299308820023,
          3533694099712346840976720429118273017732861327520099614101320526970149507])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(236)

if __name__=="__main__":
    unittest.main()
