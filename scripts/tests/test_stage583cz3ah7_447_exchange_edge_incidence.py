import unittest
from scripts.verify_stage583cz3ah7_447_exchange_edge_incidence import verify

class TestExchangeEdgeIncidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_symmetric_difference(self):
        self.assertEqual(self.result["symmetric_difference_edges"], [[0, 1], [2, 3]])

    def test_pair_partition(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["incident_pair_count"], 33)
        self.assertEqual(self.result["nonincident_pair_count"], 120)

    def test_every_changed_pair_is_incident(self):
        self.assertEqual(self.result["changed_pair_count"], 32)
        self.assertEqual(self.result["changed_incident_pair_count"], 32)
        self.assertEqual(self.result["changed_nonincident_pair_count"], 0)

    def test_unique_incident_exception_and_conservation(self):
        self.assertEqual(self.result["incident_preserved_pair_count"], 1)
        self.assertEqual(self.result["exceptional_pair"], [[0, 1], [2, 3]])
        self.assertEqual(self.result["scenario_count"], 578)

if __name__ == "__main__":
    unittest.main()
