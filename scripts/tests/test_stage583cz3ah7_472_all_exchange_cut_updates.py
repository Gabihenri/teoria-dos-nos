import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.verify_stage583cz3ah7_472_all_exchange_cut_updates import verify


class TestAllExchangeCutUpdates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_exhaustive_exchange_domain_is_nonempty_and_complete(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertGreater(self.result["valid_ordered_exchange_witnesses"], 0)
        self.assertEqual(self.result["distinct_removed_edges_seen"], 18)

    def test_cut_update_identity_holds_for_every_exchange(self):
        self.assertTrue(self.result["all_cut_update_identities_verified"])

    def test_slope_change_histogram_is_consistent(self):
        total = sum(self.result["slope_drop_histogram"].values())
        self.assertEqual(total, self.result["valid_ordered_exchange_witnesses"])


if __name__ == "__main__":
    unittest.main()
