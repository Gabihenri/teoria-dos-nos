import unittest

from scripts.verify_stage583cz3ah7_456_all_edge_response_classes import (
    _complete_signature, _numeric_signature, verify,
)


class TestAllEdgeResponseClasses(unittest.TestCase):
    def test_signatures_distinguish_numeric_and_selected_tree_behavior(self):
        a = [{"delta": -1, "mst_cost": 14, "mst_count": 1,
              "secondary_minimum": 120, "secondary_minimizer_count": 1,
              "selected_trees": [[[0, 1], [1, 2]]]}]
        b = [{"delta": -1, "mst_cost": 14, "mst_count": 1,
              "secondary_minimum": 120, "secondary_minimizer_count": 1,
              "selected_trees": [[[0, 2], [1, 2]]]}]
        self.assertEqual(_numeric_signature(a), _numeric_signature(b))
        self.assertNotEqual(_complete_signature(a), _complete_signature(b))

    def test_full_census_covers_all_edges_and_admissible_scenarios(self):
        result = verify()
        self.assertEqual(result["vertices"], 8)
        self.assertEqual(result["edges"], 18)
        self.assertEqual(len(result["edge_profiles"]), 18)
        self.assertEqual(
            result["scenario_count"] + result["excluded_count"], 72
        )
        self.assertEqual(
            sum(item["class_size"] for item in result["numeric_response_classes"]), 18
        )
        self.assertEqual(
            sum(item["class_size"] for item in result["complete_response_classes"]), 18
        )
        self.assertEqual(result["baseline"]["mst_cost"], 15)
        self.assertEqual(result["baseline"]["secondary_minimum"], 124)

    def test_each_edge_profile_matches_its_admissible_delta_domain(self):
        result = verify()
        for item in result["edge_profiles"]:
            self.assertTrue(all(delta in (-2, -1, 1, 2)
                                for delta in item["admissible_deltas"]))
            self.assertEqual(len(item["profiles"]), len(item["admissible_deltas"]))
            self.assertTrue(all(row["new_weight"] > 0 for row in item["profiles"]))


if __name__ == "__main__":
    unittest.main()
