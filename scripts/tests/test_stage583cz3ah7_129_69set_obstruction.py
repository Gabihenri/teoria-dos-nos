import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_129_69set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7129", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7129Tests(unittest.TestCase):
    def test_sixty_eight_generator_star_exception(self):
        counts = [0] * 68
        counts[0] = 68
        self.assertEqual(ah.generated_69sets_upper_bound(*counts),
                         sum(ah.C(68, r) for r in range(2, 68)) + 1)

    def test_direct_sixty_ninth_set_generator(self):
        counts = [0] * 67 + [1]
        self.assertEqual(ah.generated_69sets_upper_bound(*counts), 1)

    def test_star_exception_is_choose_68(self):
        self.assertEqual(ah.C(7, 68), 0)
        self.assertEqual(ah.C(68, 68), 1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7, *([7] + [0] * 67)),
                                ah.deficit(69, 7))

    def test_small_parameter_grid(self):
        rows = ah.audit_parameters(2, 2)
        self.assertEqual(rows[0]["parameter_vectors"], 3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_69"], rows[0]["target_D69"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(69, 203) - ah.deficit(68, 203),
                         -41036730995998959816333466900821280977029520078989552)
        self.assertEqual(ah.deficit(69, 204) - ah.deficit(68, 204),
                         341489301388524142988331780462082153136615346945491103)
        for m in range(204, 215):
            self.assertGreaterEqual(ah.deficit(69, m), ah.deficit(68, m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(204, 209)],
          [25711005917646136680742125966782852384508141462517319993504872,
           51422012176781574750008394921897485231098436061649986932514311,
           102844025460104515657587138441457245650085893487205054859494564,
           205688053450190911415012137718037349792970145737213882497000168,
           411376111960345583029699997106320416571537009000035310550008680])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(203)

if __name__ == "__main__":
    unittest.main()
