import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_113_53set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7113",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7113Tests(unittest.TestCase):
    def test_fifty_two_generator_star_exception(self):
        counts=[0]*52
        counts[0]=52
        self.assertEqual(ah.generated_53sets_upper_bound(*counts),
                         sum(ah.C(52,r) for r in range(2,52))+1)

    def test_direct_fifty_third_set_generator(self):
        counts=[0]*51+[1]
        self.assertEqual(ah.generated_53sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_53"],rows[0]["target_D53"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(53,155)-ah.deficit(52,155),
                         -4090637564436303607144031428866130157268)
        self.assertEqual(ah.deficit(53,156)-ah.deficit(52,156),
                         25757203013752811610301899054057261048709)
        for m in range(156,167):
            self.assertGreaterEqual(ah.deficit(53,m),ah.deficit(52,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(156,161)],
          [91343639620028081699942730555133387689727589880,
           182687304997259177152697071412165829436716236269,
           365374695447402524436436188018091678777475941050,
           730749587173626095764436254331436826653300020947,
           1461499566904894285312000265253380591503296311580])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(155)

if __name__=="__main__":
    unittest.main()
