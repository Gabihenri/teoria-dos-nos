import sys
import unittest
from pathlib import Path


class TestAH485MixedMomentReversal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from scripts.verify_stage583cz3ah7_485_mixed_moment_reversal import verify
        cls.result = verify()

    def test_all_transpose_equalities(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(self.result["mixed_moment_transpose_equalities"], 192)
        self.assertTrue(self.result["all_reversal_transpose_identities_verified"])

    def test_self_reversing_and_paired_classes(self):
        self.assertEqual(self.result["self_reversing_class_equalities"], 96)
        self.assertEqual(self.result["paired_reverse_class_equalities"], 96)
        self.assertEqual(sum(row["self_reversing"] for row in self.result["class_audit"].values()), 4)

    def test_reverse_class_sizes(self):
        for row in self.result["class_audit"].values():
            self.assertEqual(row["class_size"], row["reverse_class_size"])
            self.assertTrue(row["all_transpose_equalities_verified"])


if __name__ == "__main__":
    unittest.main()
