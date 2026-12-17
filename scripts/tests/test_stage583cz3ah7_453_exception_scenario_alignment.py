import unittest

from scripts.verify_stage583cz3ah7_453_exception_scenario_alignment import (
    aligned_scenario_key, compare_aligned_scenarios, EDGE_01, EDGE_23
)


class TestExceptionScenarioAlignment(unittest.TestCase):
    def test_key_is_independent_of_edge_storage_order(self):
        row = {"edges": [[4, 5], [0, 1]], "deltas": [-1, 1]}
        self.assertEqual(aligned_scenario_key(row, EDGE_01, (4, 5)), (1, -1))

    def test_rejects_mismatched_edge_pair(self):
        row = {"edges": [[4, 5], [7, 8]], "deltas": [-1, 1]}
        with self.assertRaises(AssertionError):
            aligned_scenario_key(row, EDGE_01, (4, 5))

    def test_aligns_and_detects_scenario_difference(self):
        pairing = {
            "pair_count": 153,
            "scenario_count": 4,
            "reciprocal_transition_pairing": [{
                "common_companion_edge": [4, 5],
                "edge_01_pair": [[0, 1], [4, 5]],
                "edge_23_pair": [[2, 3], [4, 5]],
            }]
        }
        records = [
            {"edges": [[0, 1], [4, 5]], "deltas": [-1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 2},
            {"edges": [[0, 1], [4, 5]], "deltas": [1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": -6},
            {"edges": [[2, 3], [4, 5]], "deltas": [1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 2},
            {"edges": [[2, 3], [4, 5]], "deltas": [-1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = compare_aligned_scenarios(pairing, records)
        self.assertEqual(result["scenario_equal_count"], 1)
        self.assertEqual(result["scenario_different_count"], 1)
        rows = result["comparisons"][0]["scenarios"]
        self.assertEqual(rows[0]["exchanged_edge_delta"], -1)
        self.assertEqual(rows[1]["exchanged_edge_delta"], 1)


if __name__ == "__main__":
    unittest.main()
