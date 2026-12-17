import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_130_70set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7130", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7130Tests(unittest.TestCase):
    def test_sixty_nine_generator_star_exception(self):
        counts = [0] * 69
        counts[0] = 69
        self.assertEqual(ah.generated_70sets_upper_bound(*counts),
                         sum(ah.C(69, r) for r in range(2, 69)) + 1)

    def test_direct_seventieth_set_generator(self):
        counts = [0] * 68 + [1]
        self.assertEqual(ah.generated_70sets_upper_bound(*counts), 1)

    def test_star_exception_is_choose_69(self):
        self.assertEqual(ah.C(7, 69), 0)
        self.assertEqual(ah.C(69, 69), 1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7, *([7] + [0] * 68)),
                                ah.deficit(70, 7))

    def test_small_parameter_grid(self):
        rows = ah.audit_parameters(2, 2)
        self.assertEqual(rows[0]["parameter_vectors"], 3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_70"], rows[0]["target_D70"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(70, 206) - ah.deficit(69, 206),
                         -267784881770774241013382204597466717088996962474279211)
        self.assertEqual(ah.deficit(70, 207) - ah.deficit(69, 207),
                         2262196998329063619821740653895331641673806810303718027)
        for m in range(207, 218):
            self.assertGreaterEqual(ah.deficit(70, m), ah.deficit(69, m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(207, 212)],
          [205688051187993913085948517896296695897638504063407072193282141,
           411376104638184824500960655614334045690608649800620954690296178,
           822752216598530407530660652720654462262145658800656265240318794,
           1645504449934675448914078107793947325001166510018754741957175467,
           3291008933344580165533669820293171450956083404872393906867412547])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(206)

if __name__ == "__main__":
    unittest.main()
