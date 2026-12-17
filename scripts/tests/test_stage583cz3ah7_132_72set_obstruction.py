import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_132_72set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7132", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7132Tests(unittest.TestCase):
    def test_seventy_one_generator_star_exception(self):
        counts = [0] * 71
        counts[0] = 71
        self.assertEqual(ah.generated_72sets_upper_bound(*counts),
                         sum(ah.C(71, r) for r in range(2, 71)) + 1)

    def test_direct_seventy_second_set_generator(self):
        counts = [0] * 70 + [1]
        self.assertEqual(ah.generated_72sets_upper_bound(*counts), 1)

    def test_star_exception_is_choose_71(self):
        self.assertEqual(ah.C(7, 71), 0)
        self.assertEqual(ah.C(71, 71), 1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7, *([7] + [0] * 70)),
                                ah.deficit(72, 7))

    def test_small_parameter_grid(self):
        rows = ah.audit_parameters(2, 2)
        self.assertEqual(rows[0]["parameter_vectors"], 3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_72"], rows[0]["target_D72"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(72, 212) - ah.deficit(71, 212),
                         -11418341120598503006411836124843681186926815207405110089)
        self.assertEqual(ah.deficit(72, 213) - ah.deficit(71, 213),
                         99342497095293189738351427761168216073468873492561184900)
        for m in range(213, 224):
            self.assertGreaterEqual(ah.deficit(72, m), ah.deficit(71, m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(213, 218)],
          [13164035647867428774746040005218439175960522653264759181026025769,
           26328071395077354644785269748788306113089261379998391854613251135,
           52656143111018882816647114725454567759370533354257034601720291913,
           105312286955186897225940043860341520019821220021954206779258500411,
           210624575376672057637171716539547809041802746670788688710152819011])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(212)

if __name__ == "__main__":
    unittest.main()
