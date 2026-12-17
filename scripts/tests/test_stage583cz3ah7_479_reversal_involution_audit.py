import json
import sys
import unittest
from pathlib import Path


class TestReversalInvolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_479_reversal_involution_audit import verify
            cls.result = verify()

    def test_directed_exchanges_pair_without_fixed_points(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["reverse_pairs"], 414348)

    def test_incidence_class_reversal_structure(self):
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(len(self.result["self_reversing_classes"]), 4)
        self.assertEqual(len(self.result["paired_class_pairs"]), 2)

    def test_all_histograms_reflect_under_reversal(self):
        self.assertTrue(self.result["all_reverse_classes_exist"])
        self.assertTrue(self.result["all_reverse_histograms_are_reflections"])
        self.assertTrue(self.result["all_self_reversing_histograms_are_symmetric"])


if __name__ == "__main__":
    unittest.main()
