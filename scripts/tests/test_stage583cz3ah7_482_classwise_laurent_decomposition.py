import json
import sys
import unittest
from pathlib import Path


class TestClasswiseLaurentDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_482_classwise_laurent_decomposition import verify
            cls.result = verify()

    def test_class_partition(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["incidence_class_count"], 8)
        self.assertEqual(self.result["self_reversing_class_count"], 4)
        self.assertEqual(self.result["reverse_class_pair_count"], 2)
        self.assertTrue(self.result["sum_of_class_polynomials_equals_global"])

    def test_reciprocity_holds_classwise(self):
        self.assertTrue(self.result["global_reciprocity_decomposes_classwise"])
        self.assertEqual(self.result["global_moments_orders_1_to_4"]["1"], 0)
        self.assertEqual(self.result["global_moments_orders_1_to_4"]["3"], 0)

    def test_class_coefficients_are_present(self):
        self.assertEqual(len(self.result["class_laurent_data"]), 6)
        for data in self.result["class_laurent_data"].values():
            self.assertGreater(data["count"], 0)
            self.assertIn("2", data["moments_1_to_4"])


if __name__ == "__main__":
    unittest.main()
