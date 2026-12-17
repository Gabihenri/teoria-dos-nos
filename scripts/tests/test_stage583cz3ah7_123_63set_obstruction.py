import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_123_63set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7123",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7123Tests(unittest.TestCase):
    def test_sixty_two_generator_star_exception(self):
        counts=[0]*62
        counts[0]=62
        self.assertEqual(ah.generated_63sets_upper_bound(*counts),
                         sum(ah.C(62,r) for r in range(2,62))+1)

    def test_direct_sixty_third_set_generator(self):
        counts=[0]*61+[1]
        self.assertEqual(ah.generated_63sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_63"],rows[0]["target_D63"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(63,185)-ah.deficit(62,185),
                         -537022728568341477273533975314953513813614434790)
        self.assertEqual(ah.deficit(63,186)-ah.deficit(62,186),
                         4061684743285767472478949875439054422972833634235)
        for m in range(186,197):
            self.assertGreaterEqual(ah.deficit(63,m),ah.deficit(62,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(186,191)],
          [98079681320007715697762618778513318224481447375655559344,
           196159366701700174681292710035976511888017317724144764083,
           392318746662500036356570792055870600723104931994019311670,
           784637523684725636617105247495037689239933622128344931993,
           1569275108088902401042137821756668354067314760537302469884])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(185)

if __name__=="__main__":
    unittest.main()
