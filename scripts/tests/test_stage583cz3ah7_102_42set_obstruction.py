import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_102_42set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah7102",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7102Tests(unittest.TestCase):
    def test_forty_one_generator_star_exception(self):
        counts=[0]*41
        counts[0]=41
        self.assertEqual(ah.generated_42sets_upper_bound(*counts),2**41-42)

    def test_direct_forty_second_set_generator(self):
        counts=[0]*40+[1]
        self.assertEqual(ah.generated_42sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(2,2)
        self.assertEqual(rows[0]["parameter_vectors"],3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_42"],rows[0]["target_D42"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(42,122)-ah.deficit(41,122),-5273724786560252406267297374279)
        self.assertEqual(ah.deficit(42,123)-ah.deficit(41,123),25824731650094873014707349789253)
        for m in range(123,134):
            self.assertGreaterEqual(ah.deficit(42,m),ah.deficit(41,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(123,128)],
          [10633607743563078012881799523050401165,
           21267241311857806120636613753450596380,
           42534570645360135646397084163545313912,
           85069344503590472794047005604241050169,
           170139095432921348590599685762782940067])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(122)

if __name__=="__main__":
    unittest.main()
