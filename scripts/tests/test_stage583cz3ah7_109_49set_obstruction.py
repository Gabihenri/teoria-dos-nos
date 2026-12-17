import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_109_49set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7109",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7109Tests(unittest.TestCase):
    def test_forty_eight_generator_star_exception(self):
        counts=[0]*48
        counts[0]=48
        self.assertEqual(ah.generated_49sets_upper_bound(*counts),2**48-49)

    def test_direct_forty_ninth_set_generator(self):
        counts=[0]*47+[1]
        self.assertEqual(ah.generated_49sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_49"],rows[0]["target_D49"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(49,143)-ah.deficit(48,143),-2362726221610090080705030646863657120)
        self.assertEqual(ah.deficit(49,144)-ah.deficit(48,144),13676777482237045695654483517263583417)
        for m in range(144,155):
            self.assertGreaterEqual(ah.deficit(49,m),ah.deficit(48,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(144,149)],
          [22300631787671985857211844431177312050424928,
           44601277252121453951469384516838141364439897,
           89202600260027797834256017407188128246950954,
           178405305785869391981134929882838079456223959,
           356810822103366376587515649902599804837085204])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(143)

if __name__=="__main__":
    unittest.main()
