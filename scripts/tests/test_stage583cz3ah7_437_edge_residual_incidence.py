import unittest

from scripts.verify_stage583cz3ah7_437_edge_residual_incidence import edge_residual_profiles


class TestEdgeResidualIncidence(unittest.TestCase):
    def test_attributes_each_pair_scenario_to_both_edges(self):
        profiles = [
            {
                "edges": [[0, 1], [0, 2]],
                "nonzero_records": [
                    {"direction": "--", "mst_cost_interaction": 1, "secondary_interaction": 0},
                    {"direction": "+-", "mst_cost_interaction": 0, "secondary_interaction": -2},
                ],
            },
            {
                "edges": [[0, 1], [1, 3]],
                "nonzero_records": [
                    {"direction": "++", "mst_cost_interaction": 0, "secondary_interaction": 3},
                ],
            },
        ]
        result = edge_residual_profiles(profiles)
        by_edge = {tuple(row["edge"]): row for row in result}
        self.assertEqual(by_edge[(0, 1)]["pair_incidence"], 2)
        self.assertEqual(by_edge[(0, 1)]["nonzero_scenario_incidence"], 3)
        self.assertEqual(by_edge[(0, 1)]["cost_nonzero_incidence"], 1)
        self.assertEqual(by_edge[(0, 2)]["nonzero_scenario_incidence"], 2)
        self.assertEqual(by_edge[(1, 3)]["directional_nonzero_incidence"], {"++": 1})

    def test_zero_residual_pairs_do_not_enter_nonzero_profiles(self):
        result = edge_residual_profiles([
            {"edges": [[0, 1], [0, 2]], "nonzero_records": []}
        ])
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
