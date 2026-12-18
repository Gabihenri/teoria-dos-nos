import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7378", ROOT / "verify_stage583cz3ah7_378_exhaustive_collapse_audit.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


class ExhaustiveCollapseAuditTests(unittest.TestCase):
    def test_pairing_enumerator_counts_small_sets(self):
        self.assertEqual(len(list(M.perfect_matchings((0, 1)))), 1)
        self.assertEqual(len(list(M.perfect_matchings((0, 1, 2, 3)))), 3)
        self.assertEqual(len(list(M.perfect_matchings((0, 1, 2, 3, 4, 5)))), 15)

    def test_permutation_cycles_partition_darts(self):
        cycles = M.permutation_cycles({0: 1, 1: 0, 2: 3, 3: 2})
        self.assertEqual({x for cycle in cycles for x in cycle}, {0, 1, 2, 3})
        self.assertEqual(len(cycles), 2)

    def test_exhaustive_audit_is_bounded(self):
        with self.assertRaises(ValueError):
            M.exhaustive_collapse_audit(4)

    def test_all_connected_systems_up_to_three_edges_collapse(self):
        report = M.verify()
        self.assertGreater(report["connected_rotation_systems_tested"], 0)
        self.assertEqual(report["failure_count"], 0)
        self.assertEqual(report["max_edges"], 3)

    def test_report_does_not_claim_unbounded_general_theorem(self):
        report = M.verify()
        self.assertIn("not a proof for arbitrary size", report["claim_scope"])


if __name__ == "__main__":
    unittest.main()
