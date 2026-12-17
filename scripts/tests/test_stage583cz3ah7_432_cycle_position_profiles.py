import unittest

from scripts.verify_stage583cz3ah7_432_cycle_position_profiles import pair_geometry

TREE = {(0, 2), (1, 3), (2, 3), (2, 4), (2, 7), (4, 5), (6, 7)}


class TestCyclePositionProfiles(unittest.TestCase):
    def test_chord_tree_pair_records_cycle_length_and_position(self):
        result = pair_geometry(((0, 1), (0, 2)), TREE)
        self.assertEqual(result["type"], "chord_tree")
        self.assertEqual(result["fundamental_cycle_length"], 4)
        self.assertEqual(result["distance_to_nearest_chord_endpoint"], 0)

    def test_tree_tree_pair_records_shared_endpoint(self):
        result = pair_geometry(((0, 2), (2, 3)), TREE)
        self.assertEqual(result["type"], "tree_tree")
        self.assertEqual(result["shared_endpoints"], [2])
        self.assertEqual(result["minimum_endpoint_tree_distance"], 0)

    def test_disjoint_tree_edges_have_positive_endpoint_distance(self):
        result = pair_geometry(((0, 2), (1, 3)), TREE)
        self.assertEqual(result["type"], "tree_tree")
        self.assertGreater(result["minimum_endpoint_tree_distance"], 0)


if __name__ == "__main__":
    unittest.main()
