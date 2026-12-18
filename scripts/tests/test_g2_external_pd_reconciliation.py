import unittest

from scripts.verify_g2_l3_external_pd_reconciliation import (
    ACTUAL_PICTURED_ENDPOINT,
    CLAIMED_FIXED_CLASP,
    INITIAL,
    audit,
    independent_bracket,
    load_fixture,
    reconcile_state,
)


class G2ExternalPDReconciliationTests(unittest.TestCase):
    def test_three_state_brackets_reproduced_independently(self):
        result = audit()
        self.assertEqual(result["states"]["omega1"]["span"], 20)
        self.assertEqual(result["states"]["claimed_fixed_clasp_target"]["span"], 4)
        self.assertEqual(result["states"]["omega5_fixed_orientation"]["span"], 20)

    def test_initial_port_order_reconciles(self):
        result = audit()
        self.assertTrue(result["states"]["omega1"]["understrand_pairs_match_imported_ledger"])

    def test_actual_endpoint_port_order_reconciles(self):
        result = audit()
        self.assertEqual(
            result["states"]["omega5_fixed_orientation"]["cyclic_port_rotations"],
            {"a": 2, "b": 3, "c": 1, "d": 2, "z0": 1, "z1": 2, "z2": 0},
        )

    def test_claimed_endpoint_port_order_reconciles(self):
        result = audit()
        self.assertEqual(
            result["states"]["claimed_fixed_clasp_target"]["cyclic_port_rotations"],
            {"a": 1, "b": 0, "c": 0, "d": 3, "z0": 1, "z1": 2, "z2": 0},
        )

    def test_rejects_understrand_disagreement(self):
        data = load_fixture()
        data["overstrand_pairs"]["omega1"]["a"][1] = [0, 2]
        with self.assertRaises(AssertionError):
            reconcile_state(data, "omega1", INITIAL)

    def test_rejects_incomplete_port_map(self):
        data = load_fixture()
        data["connections"].pop()
        with self.assertRaises(AssertionError):
            reconcile_state(data, "omega1", INITIAL)

    def test_scope_does_not_claim_figure_reconstruction(self):
        result = audit()
        self.assertFalse(result["source_figure_independently_reconstructed"])
        self.assertFalse(result["planarity_independently_certified"])


if __name__ == "__main__":
    unittest.main()

# CI rerun marker after direct-execution import-path correction.
