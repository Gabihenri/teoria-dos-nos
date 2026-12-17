import unittest
from fractions import Fraction

from scripts.verify_stage583cz3ah7_465_one_switch_transition_structure import verify


class TestOneSwitchTransitionStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_edges_have_at_most_one_transition(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["transition_count"], 18)
        for event in self.result["edge_events"]:
            self.assertTrue(event["transition_exists"])
            Fraction(event["critical_delta"])

    def test_transition_families_are_disjoint_and_union_at_threshold(self):
        for event in self.result["edge_events"]:
            left = {tuple(tuple(e) for e in tree) for tree in event["left_minimizing_family"]}
            right = {tuple(tuple(e) for e in tree) for tree in event["right_minimizing_family"]}
            at = {tuple(tuple(e) for e in tree) for tree in event["critical_minimizing_family"]}
            self.assertFalse(left & right)
            self.assertEqual(at, left | right)
            self.assertEqual(event["critical_tree_count"], len(at))

    def test_threshold_weight_and_secondary_scores_are_exact(self):
        for event in self.result["edge_events"]:
            Fraction(event["weight_at_event"])
            for score in event["secondary_scores_at_critical"]:
                Fraction(score)


if __name__ == "__main__":
    unittest.main()
