import sys
import unittest
from pathlib import Path


class TestAH486IndependentMomentBasis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from scripts.verify_stage583cz3ah7_486_independent_moment_basis import verify
        cls.result = verify()

    def test_exact_basis_size(self):
        self.assertEqual(self.result["total_mixed_moment_slots"], 192)
        self.assertEqual(self.result["independent_mixed_moments"], 104)
        self.assertEqual(self.result["reconstructed_or_redundant_slots"], 88)
        self.assertEqual(self.result["compression_ratio"], "104/192")
        self.assertTrue(self.result["all_redundancies_certified_by_reversal"])

    def test_four_self_reversing_classes(self):
        self_reversing = [r for r in self.result["class_basis"].values() if r["self_reversing"]]
        self.assertEqual(len(self_reversing), 4)
        self.assertTrue(all(r["independent_count"] == 14 for r in self_reversing))

    def test_two_reverse_pairs(self):
        paired = [r for r in self.result["class_basis"].values() if not r["self_reversing"]]
        self.assertEqual(len(paired), 4)
        self.assertEqual(sum(r["independent_count"] for r in paired), 48)
        self.assertEqual(sum(bool(r.get("reconstructed_by_transposition")) for r in paired), 2)


if __name__ == "__main__":
    unittest.main()
