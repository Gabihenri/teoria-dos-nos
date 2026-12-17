import unittest

from scripts.verify_stage583cz3ah7_452_exact_residual_value_pairing import compare_profiles


class TestExactResidualValuePairing(unittest.TestCase):
    def setUp(self):
        matches = []
        self.records = []
        for i in range(16):
            base = 10 * i
            left = [[base, base + 1], [base + 1, base + 2]]
            right = [[base + 1, base + 2], [base + 2, base + 3]]
            matches.append({
                "common_companion_edge": [i + 1, i + 2],
                "edge_01_pair": left,
                "edge_23_pair": right,
                "scenario_count_each": 2,
            })
            left_values = [(0, 2), (1, 0)]
            right_values = [(1, 0), (0, 2)]
            for a, b in left_values:
                self.records.append({"edges": left, "mst_cost_interaction": a, "secondary_interaction": b})
            for a, b in right_values:
                self.records.append({"edges": right, "mst_cost_interaction": a, "secondary_interaction": b})
        self.pairing = {
            "pair_count": 153,
            "scenario_count": 578,
            "matched_pair_count": 16,
            "reciprocal_transition_pairing": matches,
        }

    def test_exact_joint_multiset_is_order_independent(self):
        result = compare_profiles(self.pairing, self.records)
        self.assertEqual(result["exact_joint_value_multiset_equal_match_count"], 16)
        self.assertTrue(all(row["exact_joint_value_multiset_equal"] for row in result["comparisons"]))

    def test_detects_same_marginals_but_different_joint_values(self):
        self.records[-2]["mst_cost_interaction"] = 0
        self.records[-1]["mst_cost_interaction"] = 1
        result = compare_profiles(self.pairing, self.records)
        self.assertEqual(result["exact_joint_value_multiset_equal_match_count"], 15)
        self.assertTrue(all(row["exact_joint_value_multiset_equal"] for row in result["comparisons"][:-1]))
        self.assertFalse(result["comparisons"][-1]["exact_joint_value_multiset_equal"])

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
