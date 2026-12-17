import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_103_43set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7103",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7103Tests(unittest.TestCase):
    def test_forty_two_generator_star_exception(self):
        counts=[0]*42
        counts[0]=42
        self.assertEqual(ah.generated_43sets_upper_bound(*counts),2**42-43)

    def test_direct_forty_third_set_generator(self):
        counts=[0]*41+[1]
        self.assertEqual(ah.generated_43sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_43"],rows[0]["target_D43"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(43,125)-ah.deficit(42,125),-33731151496385419755430950032780)
        self.assertEqual(ah.deficit(43,126)-ah.deficit(42,126),169481718705115833081846200384565)
        for m in range(126,137):
            self.assertGreaterEqual(ah.deficit(43,m),ah.deficit(42,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(126,131)],
          [85069175021871767678213923758040665604,
           170138519525462240472260929362281720813,
           340277614958383589062860615125064665960,
           680556558742807486313030621133065641196,
           1361115775137695589000680024032003895736])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(125)

if __name__=="__main__":
    unittest.main()
