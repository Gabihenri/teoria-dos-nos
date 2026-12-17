import json
import sys
import unittest
from pathlib import Path


class TestOddObservableCancellation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_480_odd_moment_cancellation import verify
            cls.result = verify()

    def test_global_odd_moments_vanish(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["reverse_pairs"], 414348)
        self.assertTrue(self.result["all_odd_global_moments_through_order_7_vanish"])
        for k in ("1", "3", "5", "7"):
            self.assertEqual(self.result["global_moments_orders_1_to_7"][k], 0)

    def test_histogram_is_symmetric(self):
        self.assertTrue(self.result["global_histogram_is_symmetric"])

    def test_classwise_cancellation(self):
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertTrue(self.result["all_self_reversing_classes_have_zero_odd_moments"])
        self.assertTrue(self.result["all_reverse_class_odd_moments_cancel"])


if __name__ == "__main__":
    unittest.main()
