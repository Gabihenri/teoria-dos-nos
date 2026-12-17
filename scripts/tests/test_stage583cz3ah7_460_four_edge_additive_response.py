import unittest

from scripts.verify_stage583cz3ah7_460_four_edge_additive_response import verify


class TestFourEdgeAdditiveResponse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_baseline(self):
        self.assertEqual(self.result["baseline"]["mst_cost"], 15)
        self.assertEqual(self.result["baseline"]["mst_count"], 2)
        self.assertEqual(self.result["baseline"]["all_secondary_scores"], [124, 132])

    def test_four_edges_are_certified(self):
        self.assertEqual(
            [item["edge"] for item in self.result["target_edges"]],
            [[1, 5], [1, 6], [4, 6], [5, 6]],
        )
        for item in self.result["target_edges"]:
            self.assertEqual(item["admissible_deltas"], [-3, -2, -1, 1, 2, 3])
            for profile in item["profiles"]:
                self.assertTrue(profile["mst_family_unchanged"])
                self.assertTrue(profile["edge_absent_from_every_mst"])
                self.assertEqual(profile["secondary_sensitivity_coefficients"], [1, 1])
                self.assertEqual(
                    profile["all_secondary_scores"],
                    profile["baseline_secondary_scores_shifted"],
                )

    def test_common_response(self):
        self.assertTrue(self.result["common_response"]["all_target_edges_share_same_response"])
        self.assertEqual(self.result["common_response"]["secondary_minimum_formula"], "124 + delta")


if __name__ == "__main__":
    unittest.main()
