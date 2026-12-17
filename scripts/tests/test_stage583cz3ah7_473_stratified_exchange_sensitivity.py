import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_473_stratified_exchange_sensitivity import verify


class TestStratifiedExchangeSensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_witness_total_matches_ah472(self):
        self.assertEqual(self.result["spanning_trees"], 8712)
        self.assertEqual(self.result["witnesses"], 1860912)
        self.assertTrue(self.result["all_identities_rechecked"])

    def test_every_edge_occurs_in_each_role(self):
        self.assertEqual(len(self.result["retained_edge_strata"]), 18)
        self.assertEqual(len(self.result["removed_edge_strata"]), 18)
        self.assertEqual(len(self.result["inserted_edge_strata"]), 18)

    def test_strata_conserve_witnesses(self):
        for role in ("retained_edge_strata", "removed_edge_strata",
                     "inserted_edge_strata"):
            self.assertEqual(sum(x["count"] for x in self.result[role]),
                             self.result["witnesses"])
        self.assertGreater(self.result["distinct_exchange_triples"], 0)


if __name__ == "__main__":
    unittest.main()
