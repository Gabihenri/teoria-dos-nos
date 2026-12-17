import unittest

from scripts.verify_stage583cz3ah7_441_leave_one_pair_out_stability import (
    leave_one_pair_out,
)


def geometry(pair):
    edges = set(pair)
    if (0, 1) in edges:
        return {"type": "tree_tree"}
    return {"type": "chord_tree"}


class TestLeaveOnePairOutStability(unittest.TestCase):
    def test_removes_all_scenarios_of_each_pair(self):
        records = [
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 1], [2, 4]], "mst_cost_interaction": 0, "secondary_interaction": 1},
            {"edges": [[0, 2], [2, 4]], "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = leave_one_pair_out(records, geometry)
        self.assertEqual(result["distinct_pairs"], 3)
        self.assertEqual(result["valid_scenarios"], 4)
        self.assertEqual(result["nonzero_scenarios"], 2)
        tree = result["class_summaries"][0]
        self.assertEqual(tree["pair_count"], 2)
        self.assertEqual(tree["valid_scenarios"], 3)
        self.assertEqual(tree["nonzero_scenarios"], 2)
        # Omitting the one-scenario residual pair leaves 1 residual in 2 scenarios.
        self.assertAlmostEqual(tree["leave_one_pair_out_min"], 0.5)
        self.assertAlmostEqual(tree["leave_one_pair_out_max"], 1)

    def test_empty_classes_have_no_rate(self):
        result = leave_one_pair_out([], lambda pair: {"type": "tree_tree"})
        self.assertEqual(result["distinct_pairs"], 0)
        self.assertIsNone(result["global_full_rate"])
        self.assertIsNone(result["class_summaries"][0]["full_rate"])


if __name__ == "__main__":
    unittest.main()
