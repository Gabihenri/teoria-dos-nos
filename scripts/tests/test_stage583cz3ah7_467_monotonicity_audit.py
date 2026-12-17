import unittest

from scripts.verify_stage583cz3ah7_467_monotonicity_audit import verify


class TestSecondaryEnvelopeSlopeMonotonicity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_edges_and_switches_are_audited(self):
        self.assertEqual(self.result["edge_count"], 18)
        self.assertEqual(self.result["secondary_switch_count"], 2)

    def test_no_active_slope_monotonicity_violations(self):
        self.assertEqual(self.result["monotonicity_violation_count"], 0)

    def test_only_two_edges_have_secondary_switches(self):
        switched = []
        for row in self.result["edge_audits"]:
            count = sum(side["secondary_switch_count"] for side in row["sides"].values())
            if count:
                switched.append(tuple(row["edge"]))
        self.assertEqual(switched, [(1, 5), (4, 6)])


if __name__ == "__main__":
    unittest.main()
