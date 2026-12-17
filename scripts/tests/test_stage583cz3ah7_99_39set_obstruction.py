import importlib.util
import pathlib
import unittest

PATH=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_99_39set_obstruction.py"
SPEC=importlib.util.spec_from_file_location("ah799",PATH)
ah=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH799Tests(unittest.TestCase):
    def test_thirty_eight_generator_star_exception(self):
        counts=[0]*38
        counts[0]=38
        self.assertEqual(ah.generated_39sets_upper_bound(*counts),2**38-39)

    def test_direct_thirty_nine_set_generator(self):
        counts=[0]*37+[1]
        self.assertEqual(ah.generated_39sets_upper_bound(*counts),1)

    def test_small_parameter_grid(self):
        rows=ah.audit_parameters(1,1)
        self.assertEqual(rows[0]["parameter_vectors"],39)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_39"],rows[0]["target_D39"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(39,113)-ah.deficit(38,113),-20307204105733857681046636636)
        self.assertEqual(ah.deficit(39,114)-ah.deficit(38,114),91655649680655985540213861103)
        for m in range(114,127):
            self.assertGreaterEqual(ah.deficit(39,m),ah.deficit(38,m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(114,119)],
          [20768415760383292627530105544679628,
           41536923176416265911045751303224463,
           83074161934189785257763485341309646,
           166149053804189256570154077485586293,
           332299567479997885249562368577102332])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(113)

if __name__=="__main__":
    unittest.main()
