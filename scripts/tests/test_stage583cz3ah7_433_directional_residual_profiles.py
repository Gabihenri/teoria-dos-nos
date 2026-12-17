import unittest

from scripts.verify_stage583cz3ah7_433_directional_residual_profiles import (
    build_directional_profiles,
    direction_label,
    geometry_key,
)


class TestDirectionalResidualProfiles(unittest.TestCase):
    def test_direction_label_preserves_order(self):
        self.assertEqual(direction_label((-1, 1)), "-+")
        self.assertEqual(direction_label((1, -1)), "+-")

    def test_geometry_key_distinguishes_cycle_position(self):
        a = {
            "type": "chord_tree",
            "fundamental_cycle_length": 4,
            "tree_edge_position_from_chord_endpoint": 1,
            "distance_to_nearest_chord_endpoint": 1,
        }
        b = dict(a, tree_edge_position_from_chord_endpoint=0,
                 distance_to_nearest_chord_endpoint=0)
        self.assertNotEqual(geometry_key(a), geometry_key(b))

    def test_build_profile_keeps_zero_and_nonzero_directions(self):
        geometry = {
            "pairs": [{
                "edges": [[0, 1], [0, 2]],
                "type": "chord_tree",
                "fundamental_cycle_length": 4,
                "tree_edge_position_from_chord_endpoint": 0,
                "distance_to_nearest_chord_endpoint": 0,
            }]
        }
        records = [
            {"edges": [[0, 1], [0, 2]], "deltas": [-1, -1],
             "mst_cost_interaction": 0, "secondary_interaction": -2},
            {"edges": [[0, 2], [0, 1]], "deltas": [-1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
            {"edges": [[0, 1], [0, 2]], "deltas": [1, -1],
             "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 1], [0, 2]], "deltas": [1, 1],
             "mst_cost_interaction": 0, "secondary_interaction": 0},
        ]
        result = build_directional_profiles(records, geometry)
        self.assertEqual(result["selected_pairs"], 1)
        self.assertEqual(result["valid_scenarios"], 4)
        pair = result["pair_profiles"][0]
        self.assertEqual(pair["nonzero_direction_scenarios"], 2)
        self.assertEqual(pair["zero_direction_scenarios"], 2)
        self.assertEqual(
            [row["direction"] for row in pair["directional_scenarios"]],
            ["--", "-+", "+-", "++"],
        )

    def test_unselected_pairs_are_not_mixed_into_analysis(self):
        geometry = {"pairs": []}
        records = [{
            "edges": [[0, 1], [2, 3]], "deltas": [-1, -1],
            "mst_cost_interaction": 0, "secondary_interaction": 4,
        }]
        result = build_directional_profiles(records, geometry)
        self.assertEqual(result["selected_pairs"], 0)
        self.assertEqual(result["valid_scenarios"], 0)


if __name__ == "__main__":
    unittest.main()
