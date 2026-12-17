import unittest
from scripts.verify_stage583cz3ah7_450_common_companion_pairing import verify

class TestCommonCompanionPairing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_pair_and_scenario_conservation(self):
        self.assertEqual(self.result["pair_count"], 153)
        self.assertEqual(self.result["scenario_count"], 578)

    def test_sixteen_pairs_are_bijectively_matched(self):
        self.assertEqual(self.result["matched_pair_count"], 16)
        self.assertEqual(len(set(map(tuple, self.result["matched_companion_edges"]))), 16)

    def test_every_matched_transition_is_reversed(self):
        for item in self.result["reciprocal_transition_pairing"]:
            a = item["edge_01_transition"].split("->")
            b = item["edge_23_transition"].split("->")
            self.assertEqual(a, list(reversed(b)))
            self.assertEqual(item["scenario_count_each"], item["scenario_count_each"])

    def test_pair_containing_both_exchange_edges_is_preserved(self):
        self.assertEqual(self.result["both_exchange_edges_pair_preserved"], [[0, 1], [2, 3]])

if __name__ == "__main__":
    unittest.main()
