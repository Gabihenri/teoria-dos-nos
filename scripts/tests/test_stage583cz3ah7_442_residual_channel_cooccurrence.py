import unittest

from scripts.verify_stage583cz3ah7_442_residual_channel_cooccurrence import (
    classify_channels,
)


class TestResidualChannelCooccurrence(unittest.TestCase):
    def test_overlapping_channels_use_inclusion_exclusion(self):
        records = [
            {"edges": [[0, 1], [2, 3]], "deltas": [1, 1],
             "mst_cost_interaction": 1, "secondary_interaction": 2},
            {"edges": [[0, 1], [2, 3]], "deltas": [1, -1],
             "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [2, 4]], "deltas": [-1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 3},
            {"edges": [[0, 2], [2, 4]], "deltas": [-1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = classify_channels(records)
        self.assertEqual(result["state_counts"], {
            "neither": 1, "primary_only": 1,
            "secondary_only": 1, "both": 1,
        })
        self.assertEqual(result["primary_nonzero_scenarios"], 2)
        self.assertEqual(result["secondary_nonzero_scenarios"], 2)
        self.assertEqual(result["union_nonzero_scenarios"], 3)
        self.assertEqual(result["intersection_nonzero_scenarios"], 1)
        self.assertTrue(result["conservation"])


if __name__ == "__main__":
    unittest.main()
