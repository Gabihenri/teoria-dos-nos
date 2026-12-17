import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_128_68set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7128", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7128Tests(unittest.TestCase):
    def test_sixty_seven_generator_star_exception(self):
        counts = [0] * 67
        counts[0] = 67
        self.assertEqual(ah.generated_68sets_upper_bound(*counts),
                         sum(ah.C(67, r) for r in range(2, 67)) + 1)

    def test_direct_sixty_eighth_set_generator(self):
        counts = [0] * 66 + [1]
        self.assertEqual(ah.generated_68sets_upper_bound(*counts), 1)

    def test_star_exception_is_choose_67(self):
        self.assertEqual(ah.C(7, 67), 0)
        self.assertEqual(ah.C(67, 67), 1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7, *([7] + [0] * 66)),
                                ah.deficit(68, 7))

    def test_small_parameter_grid(self):
        rows = ah.audit_parameters(2, 2)
        self.assertEqual(rows[0]["parameter_vectors"], 3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_68"], rows[0]["target_D68"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(68, 200) - ah.deficit(67, 200),
                         -6291636218676544903756367929609172106904109913037456)
        self.assertEqual(ah.deficit(68, 201) - ah.deficit(67, 201),
                         51561602961199366147137852239541117345794958828574238)
        for m in range(201, 212):
            self.assertGreaterEqual(ah.deficit(68, m), ah.deficit(67, m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(201, 206)],
          [3213875666978353899755415633005673921229874824990221497066400,
           6427751385518310760710197413149200082000866995775401822720103,
           12855502938304702842371583075224692741843430242743899957250961,
           25711006259135438069266268955114632846590294599132666938995975,
           51422013283322940907578743519559760418987457425555067926966723])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(200)

if __name__ == "__main__":
    unittest.main()
