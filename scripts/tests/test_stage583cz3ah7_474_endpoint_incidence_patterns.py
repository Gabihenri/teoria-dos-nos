import json
import sys
import unittest
from pathlib import Path


class TestEndpointIncidencePatterns(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        result_path = Path("result.json")
        if result_path.exists():
            cls.result = json.loads(result_path.read_text(encoding="utf-8"))
        else:
            sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
            from scripts.verify_stage583cz3ah7_474_endpoint_incidence_patterns import verify
            cls.result = verify()

    def test_partition_conserves_all_exchange_witnesses(self):
        self.assertEqual(self.result["witnesses"], 1860912)
        self.assertEqual(self.result["incidence_pattern_count"], 9)

    def test_every_pattern_has_both_signs_and_zero(self):
        self.assertTrue(self.result["all_classes_mixed_sign_or_zero"])

    def test_triangle_pattern_has_symmetric_histogram(self):
        self.assertTrue(self.result["triangle_pattern_symmetric_histogram"])

    def test_pattern_counts(self):
        self.assertEqual(
            [x["witnesses"] for x in self.result["classes"]],
            [182280, 202200, 516168, 230216, 202200, 124248, 230216, 67416, 105968],
        )


if __name__ == "__main__":
    unittest.main()
