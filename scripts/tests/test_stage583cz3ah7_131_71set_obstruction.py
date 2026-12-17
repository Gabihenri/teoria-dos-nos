import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).parents[1] / "analyze_stage583cz3ah7_131_71set_obstruction.py"
SPEC = importlib.util.spec_from_file_location("ah7131", PATH)
ah = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ah)

class AH7131Tests(unittest.TestCase):
    def test_seventy_generator_star_exception(self):
        counts = [0] * 70
        counts[0] = 70
        self.assertEqual(ah.generated_71sets_upper_bound(*counts),
                         sum(ah.C(70, r) for r in range(2, 70)) + 1)

    def test_direct_seventy_first_set_generator(self):
        counts = [0] * 69 + [1]
        self.assertEqual(ah.generated_71sets_upper_bound(*counts), 1)

    def test_star_exception_is_choose_70(self):
        self.assertEqual(ah.C(7, 70), 0)
        self.assertEqual(ah.C(70, 70), 1)
        self.assertGreaterEqual(ah.missing_levels_lower_bound(7, *([7] + [0] * 69)),
                                ah.deficit(71, 7))

    def test_small_parameter_grid(self):
        rows = ah.audit_parameters(2, 2)
        self.assertEqual(rows[0]["parameter_vectors"], 3)
        self.assertGreaterEqual(rows[0]["minimum_missing_1_to_71"], rows[0]["target_D71"])

    def test_exact_improvement_threshold(self):
        self.assertEqual(ah.deficit(71, 209) - ah.deficit(70, 209),
                         -1748227397564699265874873825076879500676510807505182084)
        self.assertEqual(ah.deficit(71, 210) - ah.deficit(70, 210),
                         14989387236288057536477764575399995691740931403971341583)
        for m in range(210, 221):
            self.assertGreaterEqual(ah.deficit(71, m), ah.deficit(70, m))

    def test_universal_bounds(self):
        self.assertEqual([ah.universal_upper_bound(m) for m in range(210, 215)],
          [1645504434945288212626020571316182749601170818277823337985833884,
           3291008884879963661540098679110130074602337328296578079943023631,
           6582017818224543827073768499403301525558420733168971986810450526,
           13164035747209925870039229743569866937128738726733632673587210669,
           26328071715941528171861844976666261646281271974258642747107026012])

    def test_invalid_bound_domain(self):
        with self.assertRaises(ValueError):
            ah.universal_upper_bound(209)

if __name__ == "__main__":
    unittest.main()
