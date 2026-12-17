import unittest

from scripts.verify_stage583cz3ah7_452_exact_residual_value_pairing import compare_profiles


class TestExactResidualValuePairing(unittest.TestCase):
    def setUp(self):
        self.pairing = {
            "pair_count": 153,
            "scenario_count": 578,
            "matched_pair_count": 16,
            "reciprocal_transition_pairing": [{
                "common_companion_edge": [0, 2],
                "edge_01_pair": [[0, 1], [0, 2]],
                "edge_23_pair": [[0, 2], [2, 3]],
                "scenario_count_each": 2,
            }],
        }
        self.records = [
            {"edges": [[0, 1], [0, 2]], "mst_cost_interaction": 0, "secondary_interaction": 2},
            {"edges": [[0, 1], [0, 2]], "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [2, 3]], "mst_cost_interaction": 1, "secondary_interaction": 0},
            {"edges": [[0, 2], [2, 3]], "mst_cost_interaction": 0, "secondary_interaction": 2},
        ]

    def test_exact_joint_multiset_is_order_independent(self):
        result = compare_profiles(self.pairing, self.records)
        self.assertEqual(result["exact_joint_value_multiset_equal_match_count"], 1)
        self.assertTrue(result["comparisons"][0]["exact_joint_value_multiset_equal"])

    def test_detects_same_marginals_but_different_joint_values(self):
        self.records[-1]["mst_cost_interaction"] = 3
        result = compare_profiles(self.pairing, self.records)
        self.assertEqual(result["exact_joint_value_multiset_equal_match_count"], 0)
        self.assertFalse(result["comparisons"][0]["exact_joint_value_multiset_equal"])

    def test_preserves_multiplicity(self):
        self.records[3] = dict(self.records[2])
        result = compare_profiles(self.pairing, self.records)
        self.assertFalse(result["comparisons"][0]["exact_joint_value_multiset_equal"])

    def test_rejects_wrong_scenario_exposure(self):
        self.pairing["reciprocal_transition_pairing"][0]["scenario_count_each"] = 3
        with self.assertRaises(AssertionError):
            compare_profiles(self.pairing, self.records)


if __name__ == "__main__":
    unittest.main()
