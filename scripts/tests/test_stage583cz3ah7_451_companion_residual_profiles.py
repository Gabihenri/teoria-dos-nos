import unittest
from scripts.verify_stage583cz3ah7_451_companion_residual_profiles import verify

class TestCompanionResidualProfiles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_global_conservation(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["scenario_count"], 578)

    def test_all_sixteen_companion_matches_are_compared(self):
        self.assertEqual(self.result["matched_pair_count"], 16)
        self.assertEqual(len(self.result["profile_comparisons"]), 16)

    def test_each_profile_comparison_has_all_four_metrics(self):
        fields = {
            "state_counts",
            "primary_nonzero_scenarios",
            "secondary_nonzero_scenarios",
            "union_nonzero_scenarios",
        }
        for row in self.result["profile_comparisons"]:
            self.assertEqual(set(row["profile_equal"]), fields)
            self.assertEqual(set(row["edge_01_profile"]), fields)
            self.assertEqual(set(row["edge_23_profile"]), fields)

    def test_equal_profile_counts_are_bounded(self):
        for count in self.result["profile_field_equal_match_counts"].values():
            self.assertGreaterEqual(count, 0)
            self.assertLessEqual(count, 16)

if __name__ == "__main__":
    unittest.main()
