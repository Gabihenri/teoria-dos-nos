import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_91_31set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah791",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH791Tests(unittest.TestCase):
    def test_thirty_generator_star_exception(self):
        counts=[0]*30
        counts[0]=30
        self.assertEqual(ah.generated_31sets_upper_bound(*counts),2**30-31)

    def test_direct_thirty_one_set_generator(self):
        counts=[0]*29+[1]
        self.assertEqual(ah.generated_31sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],31)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_31"],rows[0]["target_D31"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(31,89)-ah.deficit(30,89),-7916303839991678565814)
        self.assertEqual(ah.deficit(31,90)-ah.deficit(30,90),27595326159150847463771)
        for m in range(90,101):
            self.assertGreaterEqual(ah.deficit(31,m),ah.deficit(30,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(90,95)],
          [1237702550170180524542144464,2475432695666520199931755219,
           4950964009919197835763035926,9902157649977754487690843081,
           19804774560234226607711225980])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(89)

if __name__=="__main__":
    unittest.main()
