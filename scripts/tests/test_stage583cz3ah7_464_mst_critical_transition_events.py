import unittest
from fractions import Fraction

from scripts.verify_stage583cz3ah7_464_mst_critical_transition_events import verify


class TestMSTCriticalTransitionEvents(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_event_census_and_baseline(self):
        self.assertEqual(self.result["vertices"], 8)
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["baseline_mst_cost"], 15)
        self.assertEqual(self.result["baseline_mst_count"], 2)
        self.assertEqual(self.result["critical_event_count"], len(self.result["events"]))

    def test_endpoint_families_contain_adjacent_families(self):
        for event in self.result["events"]:
            at = {tuple(tuple(e) for e in tree) for tree in event["at_event_mst_family"]}
            left = {tuple(tuple(e) for e in tree) for tree in event["left_mst_family"]}
            right = {tuple(tuple(e) for e in tree) for tree in event["right_mst_family"]}
            self.assertTrue(left <= at)
            self.assertTrue(right <= at)

    def test_all_event_deltas_are_exact_rationals(self):
        for event in self.result["events"]:
            Fraction(event["critical_delta"])
            Fraction(event["weight_at_event"])
            for score in event["secondary_scores_at_event"]:
                Fraction(score)


if __name__ == "__main__":
    unittest.main()
