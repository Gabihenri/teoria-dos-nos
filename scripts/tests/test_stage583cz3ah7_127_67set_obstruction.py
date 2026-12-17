import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_127_67set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7127",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7127Tests(unittest.TestCase):
    def test_sixty_six_generator_star_exception(self):
        counts=[0]*66
        counts[0]=66
        self.assertEqual(ah.generated_67sets_upper_bound(*counts),
                         sum(ah.C(66,r) for r in range(2,66))+1)

    def test_direct_sixty_seventh_set_generator(self):
        counts=[0]*65+[1]
        self.assertEqual(ah.generated_67sets_upper_bound(*counts),1)

    def test_star_exception_is_exactly_choose_66(self):
        self.assertEqual(ah.C(7,66),0)
        self.assertEqual(ah.C(66,66),1)
        self.assertEqual(ah.missing_levels_lower_bound(7,*([7]+[0]*65)),
                         ah.deficit(67,7))

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_67"],rows[0]["target_D67"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(67,197)-ah.deficit(66,197),
                         -965082425743434876829858558561594762681004165450036)
        self.assertEqual(ah.deficit(67,198)-ah.deficit(66,198),
                         7787192821955482200341286547285195237536670860936393)
        for m in range(198,209):
            self.assertGreaterEqual(ah.deficit(67,m),ah.deficit(66,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(198,203)],
          [401734139342375904897832347623293239577986854829020415341842,
           803468448013883097774005318867715898673790832675762016075105,
           1606937161221343503487512262812208045686743136239433114260566,
           3213874735706050617348987828953005874391014588757028552943506,
           6427750112393837024818242632777601295812865520996002016640718])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(197)

if __name__=="__main__":
    unittest.main()
