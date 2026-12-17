import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_95_35set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah795",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH795Tests(unittest.TestCase):
    def test_thirty_four_generator_star_exception(self):
        counts=[0]*34
        counts[0]=34
        self.assertEqual(ah.generated_35sets_upper_bound(*counts),2**34-35)

    def test_direct_thirty_five_set_generator(self):
        counts=[0]*33+[1]
        self.assertEqual(ah.generated_35sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],35)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_35"],rows[0]["target_D35"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(35,101)-ah.deficit(34,101),-12504322505316618251395348)
        self.assertEqual(ah.deficit(35,102)-ah.deficit(34,102),50026485567375075256081433)
        for m in range(102,114):
            self.assertGreaterEqual(ah.deficit(35,m),ah.deficit(34,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(102,107)],
          [5070177253947736840966265372804,
           10140404534381041057007786830305,
           20280984156863794872477844698900,
           40562374494412533630402776136518,
           81125561350194955031699725747072])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(101)

if __name__=="__main__":
    unittest.main()
