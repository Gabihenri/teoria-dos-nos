import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_427_two_edge_sensitivity.py"
SPEC = importlib.util.spec_from_file_location("ah7427", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
RESULT = M.verify()


class TestPairwisePerturbation(unittest.TestCase):
    def test_coverage_and_baseline(self):
        self.assertEqual(RESULT["vertices"], 8)
        self.assertEqual(RESULT["edges"], 18)
        self.assertEqual(RESULT["candidate_scenarios"], 612)
        self.assertEqual(RESULT["valid_scenarios"] + RESULT["excluded_scenarios"], 612)
        self.assertEqual(RESULT["baseline"]["mst_cost"], 15)
        self.assertEqual(RESULT["baseline"]["mst_count"], 2)
        self.assertEqual(RESULT["baseline"]["secondary_minimum"], 124)
        self.assertLessEqual(RESULT["selected_baseline_tree_preserved"], RESULT["valid_scenarios"])

    def test_all_pairwise_solutions_are_valid(self):
        self.assertTrue(all(value > 0 for value in RESULT["primary_cost_values"]))
        self.assertTrue(all(value >= 1 for value in RESULT["primary_mst_count_values"]))
        self.assertGreaterEqual(RESULT["secondary_tie_scenarios"], 0)


if __name__ == "__main__":
    unittest.main()
