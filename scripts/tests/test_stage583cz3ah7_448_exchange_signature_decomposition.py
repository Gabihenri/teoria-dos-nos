import unittest
from scripts.verify_stage583cz3ah7_448_exchange_signature_decomposition import verify

class TestExchangeSignatureDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_pair_and_scenario_conservation(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["scenario_count"], 578)

    def test_incidence_signature_partition(self):
        counts = self.result["signature_pair_counts"]
        self.assertEqual(counts["neither"], 120)
        self.assertEqual(counts["both"], 1)
        self.assertEqual(sum(counts.values()), 153)

    def test_class_changes_are_incident_and_not_both_edges(self):
        changed = self.result["changed_pair_counts_by_signature"]
        self.assertEqual(sum(changed.values()), 32)
        self.assertEqual(changed.get("neither", 0), 0)
        self.assertEqual(changed.get("both", 0), 0)

    def test_transition_decomposition_conserves_all_pairs(self):
        transitions = self.result["transition_counts_by_signature"]
        self.assertEqual(sum(sum(row.values()) for row in transitions.values()), 153)
        for signature, counts in transitions.items():
            self.assertEqual(sum(counts.values()), self.result["signature_pair_counts"][signature])

if __name__ == "__main__":
    unittest.main()
