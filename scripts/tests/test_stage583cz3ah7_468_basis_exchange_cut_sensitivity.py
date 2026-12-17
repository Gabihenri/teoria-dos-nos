import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.verify_stage583cz3ah7_468_basis_exchange_cut_sensitivity import verify


class TestSecondarySwitchBasisExchange(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_only_two_secondary_events(self):
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["secondary_event_count"], 2)

    def test_each_event_is_a_single_edge_basis_exchange(self):
        self.assertTrue(self.result["all_events_single_edge_basis_exchange"])
        for event in self.result["events"]:
            self.assertEqual(event["exchange_distance"], 1)
            self.assertEqual(len(event["left_only_edges"]), 1)
            self.assertEqual(len(event["right_only_edges"]), 1)

    def test_perturbed_edge_is_retained_and_cut_formula_holds(self):
        self.assertTrue(self.result["all_events_retain_perturbed_edge"])
        for event in self.result["events"]:
            self.assertEqual(event["left_cut_chord_count"], event["left_sensitivity_slope"])
            self.assertEqual(event["right_cut_chord_count"], event["right_sensitivity_slope"])
            self.assertGreater(event["slope_drop"], 0)


if __name__ == "__main__":
    unittest.main()
