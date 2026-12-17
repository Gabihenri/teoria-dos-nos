import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_106_46set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7106",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7106Tests(unittest.TestCase):
    def test_forty_five_generator_star_exception(self):
        counts=[0]*45
        counts[0]=45
        self.assertEqual(ah.generated_46sets_upper_bound(*counts),2**45-46)

    def test_direct_forty_sixth_set_generator(self):
        counts=[0]*44+[1]
        self.assertEqual(ah.generated_46sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_46"],rows[0]["target_D46"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(46,134)-ah.deficit(45,134),-8886269116678633271951439042226137)
        self.assertEqual(ah.deficit(46,135)-ah.deficit(45,135),48046738201427587894009848229991992)
        for m in range(135,146):
            self.assertGreaterEqual(ah.deficit(46,m),ah.deficit(45,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(135,140)],
          [43555743083769872784814711936509430878143,
           87111534214277946997217317882867091754083,
           174223230341308731634464861698156957942263,
           348446833691758276629980304690449457957979,
           696894413401798179982061771969170000056879])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(134)

if __name__=="__main__":
    unittest.main()
