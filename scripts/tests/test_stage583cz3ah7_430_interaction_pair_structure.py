import unittest

from scripts.verify_stage583cz3ah7_430_interaction_pair_structure import (
    classify_pair_structure,
)


class TestInteractionPairStructure(unittest.TestCase):
    def test_incident_edges(self):
        result = classify_pair_structure([(0, 1), (0, 2)])
        self.assertTrue(result["incident"])
        self.assertEqual(result["shared_endpoints"], [0])

    def test_disjoint_edges(self):
        result = classify_pair_structure([(0, 1), (2, 3)])
        self.assertFalse(result["incident"])
        self.assertEqual(result["shared_endpoints"], [])

    def test_two_baseline_tree_edges(self):
        result = classify_pair_structure([(0, 2), (1, 3)])
        self.assertEqual(result["tree_class"], "two_baseline_tree_edges")
        self.assertEqual(result["baseline_tree_edge_count"], 2)

    def test_one_tree_one_external(self):
        result = classify_pair_structure([(0, 1), (0, 2)])
        self.assertEqual(result["tree_class"], "one_tree_one_external")
        self.assertEqual(result["baseline_tree_edge_count"], 1)


if __name__ == "__main__":
    unittest.main()
