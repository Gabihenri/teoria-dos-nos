import unittest

from scripts.verify_stage583cz3ah7_434_full_directional_census import (
    build_full_directional_census,
    geometry_key,
    pair_geometry,
)


class TestFullDirectionalCensus(unittest.TestCase):
    def test_classifies_tree_tree_pair(self):
        geometry = pair_geometry(((0, 2), (2, 3)))
        self.assertEqual(geometry["type"], "tree_tree")
        self.assertEqual(geometry["minimum_endpoint_tree_distance"], 0)

    def test_classifies_chord_tree_pair_on_cycle(self):
        geometry = pair_geometry(((0, 1), (0, 2)))
        self.assertEqual(geometry["type"], "chord_tree")
        self.assertTrue(geometry["tree_edge_on_fundamental_cycle"])
        self.assertEqual(geometry["fundamental_cycle_length"], 4)

    def test_classifies_chord_chord_pair(self):
        geometry = pair_geometry(((0, 1), (0, 3)))
        self.assertEqual(geometry["type"], "chord_chord")
        self.assertGreaterEqual(geometry["shared_cycle_edges"], 0)
        self.assertGreaterEqual(geometry["shared_cycle_vertices"], 0)

    def test_census_keeps_zero_scenarios_and_all_directions(self):
        records = []
        for deltas, cost, secondary in [
            ((-1, -1), 0, 0),
            ((-1, 1), 0, -2),
            ((1, -1), 0, 0),
            ((1, 1), 1, 0),
        ]:
            records.append({
                "edges": [[0, 1], [0, 2]],
                "deltas": list(deltas),
                "mst_cost_interaction": cost,
                "secondary_interaction": secondary,
            })
        result = build_full_directional_census(records)
        self.assertEqual(result["valid_scenarios"], 4)
        self.assertEqual(result["distinct_edge_pairs"], 1)
        self.assertEqual(result["nonzero_scenarios"], 2)
        self.assertEqual(result["zero_scenarios"], 2)
        self.assertEqual(result["overall_direction_counts"], {
            "--": 1, "-+": 1, "+-": 1, "++": 1
        })


if __name__ == "__main__":
    unittest.main()
