import unittest
from scripts.verify_stage583cz3ah7_446_pair_class_transitions import verify

class TestPairClassTransitions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_pair_and_scenario_conservation(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["scenario_count"], 578)

    def test_transition_matrix_counts_each_pair(self):
        self.assertEqual(sum(self.result["transition_matrix_pair_counts"].values()), 153)

    def test_changed_and_preserved_partition(self):
        self.assertEqual(
            self.result["class_changed_pair_count"] + self.result["class_preserved_pair_count"],
            153,
        )
        self.assertEqual(
            self.result["class_changed_pair_count"],
            len(self.result["changed_pairs"]),
        )

    def test_fixed_residual_census_is_conserved(self):
        self.assertEqual(self.result["residual_scenario_count"], 15)
        self.assertEqual(
            sum(row["union_nonzero_scenarios"] for row in self.result["pair_records"]),
            15,
        )

if __name__ == "__main__":
    unittest.main()
