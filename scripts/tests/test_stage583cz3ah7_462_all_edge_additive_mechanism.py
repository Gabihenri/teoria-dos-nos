import unittest

from scripts.verify_stage583cz3ah7_462_all_edge_additive_mechanism import verify


class TestAllEdgeAdditiveMechanism(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_complete_edge_census(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["baseline"]["mst_cost"], 15)
        self.assertEqual(self.result["baseline"]["mst_count"], 2)
        self.assertEqual(self.result["baseline"]["all_secondary_scores"], [124, 132])
        self.assertEqual(len(self.result["edge_profiles"]), 18)

    def test_four_known_edges_are_fully_additive(self):
        expected = [[1, 5], [1, 6], [4, 6], [5, 6]]
        for edge in expected:
            row = next(item for item in self.result["edge_profiles"] if item["edge"] == edge)
            self.assertTrue(row["fully_additive_on_admissible_domain"])
            self.assertEqual(row["additive_response_deltas"], row["admissible_deltas"])

    def test_every_sensitivity_score_is_independently_recomputed(self):
        for edge in self.result["edge_profiles"]:
            for profile in edge["profiles"]:
                self.assertTrue(profile["direct_recomputation_matches"])


if __name__ == "__main__":
    unittest.main()
