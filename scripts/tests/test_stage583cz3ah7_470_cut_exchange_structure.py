import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.verify_stage583cz3ah7_470_cut_exchange_structure import verify


class TestCutExchangeStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_two_events_and_one_edge_exchanges(self):
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["event_count"], 2)
        for event in self.result["events"]:
            self.assertEqual(len(event["leaving_edge"]), 2)
            self.assertEqual(len(event["entering_edge"]), 2)

    def test_slope_drop_is_exact_cut_chord_drop(self):
        self.assertTrue(self.result["all_slope_drops_equal_cut_chord_drops"])
        self.assertEqual(
            [e["slope_drop"] for e in self.result["events"]],
            [1, 3],
        )

    def test_cut_partitions_and_exchange_edge_roles_are_recorded(self):
        for event in self.result["events"]:
            self.assertEqual(len(event["left_partition"]), 2)
            self.assertEqual(len(event["right_partition"]), 2)
            self.assertIn("leaving", event["exchange_edges_cross_old_cut"])
            self.assertIn("entering", event["exchange_edges_cross_new_cut"])


if __name__ == "__main__":
    unittest.main()
