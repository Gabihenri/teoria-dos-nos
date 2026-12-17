import unittest

from scripts.verify_stage583cz3ah7_440_residual_rates_by_pair_type import (
    classify_by_pair_type,
)


class TestResidualRatesByPairType(unittest.TestCase):
    def test_uses_all_valid_scenarios_as_denominator(self):
        records = [
            {"edges": [[0, 2], [1, 3]], "deltas": [1, 1],
             "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [1, 3]], "deltas": [1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 4], [0, 2]], "deltas": [1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 2},
            {"edges": [[0, 4], [0, 2]], "deltas": [-1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = classify_by_pair_type(records)
        by_type = {row["pair_type"]: row for row in result}
        self.assertEqual(by_type["tree_tree"]["valid_scenarios"], 2)
        self.assertEqual(by_type["tree_tree"]["nonzero_scenarios"], 1)
        self.assertEqual(by_type["tree_tree"]["nonzero_rate"], 0.5)
        self.assertEqual(by_type["chord_tree"]["valid_scenarios"], 2)
        self.assertEqual(by_type["chord_tree"]["nonzero_scenarios"], 1)
        self.assertEqual(by_type["chord_tree"]["secondary_nonzero_scenarios"], 1)
        self.assertEqual(by_type["chord_chord"]["valid_scenarios"], 0)


if __name__ == "__main__":
    unittest.main()
