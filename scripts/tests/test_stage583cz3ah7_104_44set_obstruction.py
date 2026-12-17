import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_104_44set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7104",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7104Tests(unittest.TestCase):
    def test_forty_three_generator_star_exception(self):
        counts=[0]*43
        counts[0]=43
        self.assertEqual(ah.generated_44sets_upper_bound(*counts),2**43-44)

    def test_direct_forty_fourth_set_generator(self):
        counts=[0]*42+[1]
        self.assertEqual(ah.generated_44sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_44"],rows[0]["target_D44"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(44,128)-ah.deficit(43,128),-215998297948836386999650304706244)
        self.assertEqual(ah.deficit(44,129)-ah.deficit(43,129),1112827742359350922391232631597784)
        for m in range(129,140):
            self.assertGreaterEqual(ah.deficit(44,m),ah.deficit(43,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(129,134)],
          [680555445915065126962108229900434043412,
           1361112004657872613275138851033499689897,
           2722227779795568202275818875065503590963,
           5444464254729885651480194411103923146845,
           10888945899737269796817502143314906219715])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(128)

if __name__=="__main__":
    unittest.main()
