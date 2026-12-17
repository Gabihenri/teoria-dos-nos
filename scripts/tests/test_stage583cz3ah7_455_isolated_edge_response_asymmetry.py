import unittest

from scripts.verify_stage583cz3ah7_455_isolated_edge_response_asymmetry import (
    compare_profiles,
)


class TestIsolatedEdgeResponseAsymmetry(unittest.TestCase):
    def test_complete_signatures_detect_secondary_difference(self):
        left = {
            "mst_cost": 14, "mst_count": 2, "secondary_minimum": 127,
            "secondary_minimizer_count": 1, "selected_trees": [[[0, 1], [1, 2]]],
        }
        right = {
            "mst_cost": 14, "mst_count": 2, "secondary_minimum": 119,
            "secondary_minimizer_count": 1, "selected_trees": [[[0, 1], [1, 2]]],
        }
        result = compare_profiles(left, right)
        self.assertFalse(result["equal_full_signature"])
        self.assertTrue(result["equal_mst_cost"])
        self.assertFalse(result["equal_secondary_minimum"])
        self.assertTrue(result["equal_selected_trees"])

    def test_tree_multiplicity_is_part_of_signature(self):
        left = {
            "mst_cost": 14, "mst_count": 2, "secondary_minimum": 120,
            "secondary_minimizer_count": 1, "selected_trees": [[[0, 1], [1, 2]]],
        }
        right = {
            "mst_cost": 14, "mst_count": 3, "secondary_minimum": 120,
            "secondary_minimizer_count": 1, "selected_trees": [[[0, 1], [1, 2]]],
        }
        result = compare_profiles(left, right)
        self.assertFalse(result["equal_full_signature"])
        self.assertFalse(result["equal_mst_count"])


if __name__ == "__main__":
    unittest.main()
