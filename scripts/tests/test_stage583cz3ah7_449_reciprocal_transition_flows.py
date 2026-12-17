import unittest
from scripts.verify_stage583cz3ah7_449_reciprocal_transition_flows import verify

class TestReciprocalTransitionFlows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_pair_and_scenario_conservation(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["scenario_count"], 578)

    def test_equal_changed_pair_counts(self):
        self.assertEqual(self.result["edge_01_changed_pairs"], 16)
        self.assertEqual(self.result["edge_23_changed_pairs"], 16)

    def test_each_transition_has_equal_reverse(self):
        for counts in self.result["reciprocal_transition_counts"].values():
            self.assertEqual(counts["edge_01"], counts["reverse_edge_23"])

    def test_net_class_flows_cancel(self):
        self.assertEqual(self.result["combined_net_class_balance"], {})
        self.assertEqual(self.result["edge_01_net_class_balance"], {
            "chord_chord": -10, "chord_tree": 4, "tree_tree": 6
        })
        self.assertEqual(self.result["edge_23_net_class_balance"], {
            "chord_chord": 10, "chord_tree": -4, "tree_tree": -6
        })

if __name__ == "__main__":
    unittest.main()
