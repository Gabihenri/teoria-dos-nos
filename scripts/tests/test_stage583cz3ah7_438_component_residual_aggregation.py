import unittest

from scripts.verify_stage583cz3ah7_438_component_residual_aggregation import (
    aggregate_by_component,
)


class TestComponentResidualAggregation(unittest.TestCase):
    def test_aggregates_channels_and_directions_by_component(self):
        profiles = [
            {
                "edge": [0, 1], "pair_incidence": 2,
                "nonzero_scenario_incidence": 3, "cost_nonzero_incidence": 1,
                "secondary_nonzero_incidence": 2,
                "directional_nonzero_incidence": {"++": 1, "+-": 2},
                "kind": "chord",
            },
            {
                "edge": [0, 2], "pair_incidence": 1,
                "nonzero_scenario_incidence": 2, "cost_nonzero_incidence": 0,
                "secondary_nonzero_incidence": 2,
                "directional_nonzero_incidence": {"-+": 2},
                "kind": "tree",
            },
            {
                "edge": [4, 5], "pair_incidence": 1,
                "nonzero_scenario_incidence": 1, "cost_nonzero_incidence": 0,
                "secondary_nonzero_incidence": 1,
                "directional_nonzero_incidence": {"--": 1},
                "kind": "tree",
            },
        ]
        components = [
            {"edge_nodes": [[0, 1], [0, 2]]},
            {"edge_nodes": [[4, 5]]},
        ]
        result = aggregate_by_component(profiles, components)
        self.assertEqual(result[0]["nonzero_scenario_incidence"], 5)
        self.assertEqual(result[0]["cost_nonzero_incidence"], 1)
        self.assertEqual(result[0]["secondary_nonzero_incidence"], 4)
        self.assertEqual(result[0]["directional_nonzero_incidence"],
                         {"++": 1, "+-": 2, "-+": 2})
        self.assertEqual(result[1]["tree_edge_count"], 1)

    def test_rejects_non_partitioning_components(self):
        profiles = [{
            "edge": [0, 1], "pair_incidence": 1,
            "nonzero_scenario_incidence": 1, "cost_nonzero_incidence": 0,
            "secondary_nonzero_incidence": 1,
            "directional_nonzero_incidence": {"++": 1}, "kind": "chord",
        }]
        with self.assertRaises(ValueError):
            aggregate_by_component(
                profiles, [{"edge_nodes": [[0, 1]]}, {"edge_nodes": [[0, 1]]}]
            )


if __name__ == "__main__":
    unittest.main()
