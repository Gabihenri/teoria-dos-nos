import unittest

from scripts.verify_stage583cz3ah7_443_channel_by_pair_geometry import cross_tabulate


def geometry(pair):
    if (0, 1) in pair:
        return {"type": "tree_tree"}
    if (0, 2) in pair:
        return {"type": "chord_tree"}
    return {"type": "chord_chord"}


class TestChannelByPairGeometry(unittest.TestCase):
    def test_four_states_partition_each_class(self):
        records = [
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 1, "secondary_interaction": 1},
            {"edges": [[0, 1], [2, 3]], "mst_cost_interaction": 0, "secondary_interaction": 1},
            {"edges": [[0, 2], [2, 4]], "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [2, 4]], "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 5], [2, 4]], "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = cross_tabulate(records, geometry)
        self.assertEqual(result["tree_tree"]["state_counts"]["both"], 1)
        self.assertEqual(result["tree_tree"]["secondary_nonzero_scenarios"], 2)
        self.assertEqual(result["chord_tree"]["primary_nonzero_scenarios"], 1)
        self.assertEqual(result["chord_chord"]["scenario_count"], 1)
        self.assertEqual(sum(x["scenario_count"] for x in result.values()), 5)


if __name__ == "__main__":
    unittest.main()
