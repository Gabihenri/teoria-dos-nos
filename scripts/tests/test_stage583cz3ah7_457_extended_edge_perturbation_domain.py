import unittest

from scripts.verify_stage583cz3ah7_457_extended_edge_perturbation_domain import (
    DELTAS, verify,
)


class TestExtendedEdgePerturbationDomain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_census_covers_all_edges_and_candidate_deltas(self):
        result = self.result
        self.assertEqual(result["vertices"], 8)
        self.assertEqual(result["edges"], 18)
        self.assertEqual(len(result["edge_profiles"]), 18)
        self.assertEqual(result["candidate_scenarios"], 108)
        self.assertEqual(
            result["scenario_count"] + result["excluded_count"], 108
        )

    def test_only_strictly_positive_perturbed_weights_are_admitted(self):
        result = self.result
        self.assertEqual(tuple(result["deltas_requested"]), DELTAS)
        for edge in result["edge_profiles"]:
            self.assertEqual(
                len(edge["profiles"]), len(edge["admissible_deltas"])
            )
            self.assertTrue(all(row["new_weight"] > 0 for row in edge["profiles"]))
            self.assertTrue(all(delta in DELTAS for delta in edge["admissible_deltas"]))
        for item in result["excluded_scenarios"]:
            self.assertLessEqual(
                item["baseline_weight"] + item["delta"], 0
            )

    def test_classifications_partition_all_edges(self):
        result = self.result
        for key in ("numeric_response_classes", "complete_response_classes"):
            classes = result[key]
            self.assertEqual(sum(item["class_size"] for item in classes), 18)
            self.assertEqual(
                sum(len(item["edges"]) for item in classes), 18
            )

    def test_baseline_reconstruction_remains_exact(self):
        result = self.result
        self.assertEqual(result["baseline"]["mst_cost"], 15)
        self.assertEqual(result["baseline"]["mst_count"], 2)
        self.assertEqual(result["baseline"]["secondary_minimum"], 124)
        self.assertEqual(result["baseline"]["secondary_minimizer_count"], 1)


if __name__ == "__main__":
    unittest.main()
