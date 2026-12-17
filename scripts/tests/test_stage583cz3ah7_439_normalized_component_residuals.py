import unittest

from scripts.verify_stage583cz3ah7_439_normalized_component_residuals import (
    normalized_edge_rates,
    summarize_component_rates,
)


class TestNormalizedComponentResiduals(unittest.TestCase):
    def test_normalizes_by_pair_exposure_and_compares_components(self):
        profiles = [
            {
                "edge": [0, 1], "pair_incidence": 2,
                "nonzero_scenario_incidence": 4, "cost_nonzero_incidence": 2,
                "secondary_nonzero_incidence": 3,
                "directional_nonzero_incidence": {"++": 2, "+-": 2},
            },
            {
                "edge": [1, 2], "pair_incidence": 1,
                "nonzero_scenario_incidence": 1, "cost_nonzero_incidence": 0,
                "secondary_nonzero_incidence": 1,
                "directional_nonzero_incidence": {"-+": 1},
            },
            {
                "edge": [4, 5], "pair_incidence": 1,
                "nonzero_scenario_incidence": 1, "cost_nonzero_incidence": 0,
                "secondary_nonzero_incidence": 1,
                "directional_nonzero_incidence": {"--": 1},
            },
        ]
        normalized = normalized_edge_rates(profiles)
        result = summarize_component_rates(
            normalized,
            [{"edge_nodes": [[0, 1], [1, 2]]}, {"edge_nodes": [[4, 5]]}],
        )
        self.assertEqual(normalized[0]["nonzero_scenarios_per_pair"], 2)
        self.assertAlmostEqual(result[0]["pooled_nonzero_rate"], 5 / 3)
        self.assertAlmostEqual(result[0]["mean_edge_nonzero_rate"], 1.5)
        self.assertEqual(result[1]["pooled_nonzero_rate"], 1)

    def test_rejects_zero_pair_exposure(self):
        with self.assertRaises(ValueError):
            normalized_edge_rates([{
                "edge": [0, 1], "pair_incidence": 0,
                "nonzero_scenario_incidence": 0, "cost_nonzero_incidence": 0,
                "secondary_nonzero_incidence": 0,
                "directional_nonzero_incidence": {},
            }])

    def test_rejects_components_that_do_not_partition_edges(self):
        normalized = normalized_edge_rates([{
            "edge": [0, 1], "pair_incidence": 1,
            "nonzero_scenario_incidence": 1, "cost_nonzero_incidence": 0,
            "secondary_nonzero_incidence": 1,
            "directional_nonzero_incidence": {"++": 1},
        }])
        with self.assertRaises(ValueError):
            summarize_component_rates(
                normalized,
                [{"edge_nodes": [[0, 1]]}, {"edge_nodes": [[0, 1]]}],
            )


if __name__ == "__main__":
    unittest.main()
