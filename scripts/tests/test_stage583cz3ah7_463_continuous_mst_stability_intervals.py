import unittest

from scripts.verify_stage583cz3ah7_463_continuous_mst_stability_intervals import verify


class TestContinuousMSTStabilityIntervals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_graph_and_baseline(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["baseline"]["mst_cost"], 15)
        self.assertEqual(self.result["baseline"]["mst_count"], 2)

    def test_four_exceptional_edges_have_additive_positive_interval(self):
        expected = [[1, 5], [1, 6], [4, 6], [5, 6]]
        for edge in expected:
            row = next(item for item in self.result["edge_stability_intervals"] if item["edge"] == edge)
            self.assertEqual(row["baseline_mst_membership"], "absent from every baseline MST")
            self.assertTrue(row["secondary_response_is_additive_delta"])
            interval = row["positive_perturbation_interval_after_weight_constraint"]
            self.assertIsNotNone(interval)
            self.assertIsNone(interval["upper"])
            self.assertTrue(interval["lower_open"])

    def test_all_edges_have_exact_interval_or_singleton(self):
        self.assertEqual(len(self.result["edge_stability_intervals"]), 18)
        for row in self.result["edge_stability_intervals"]:
            if row["baseline_mst_membership"] == "mixed":
                self.assertEqual(row["primary_stability_interval"], {
                    "lower": 0, "upper": 0, "endpoints": "closed singleton"
                })
            else:
                self.assertTrue(row["primary_stability_interval"]["lower_open"] or
                                row["primary_stability_interval"]["lower"] is None)
                self.assertTrue(row["primary_stability_interval"]["upper_open"] or
                                row["primary_stability_interval"]["upper"] is None)


if __name__ == "__main__":
    unittest.main()
