import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_503_hamming_weight_totals import verify

class TestAH503HammingWeightTotals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_eight_signatures(self):
        self.assertEqual(len(self.result["signature_totals"]), 8)

    def test_weight_totals(self):
        self.assertEqual(self.result["totals_by_hamming_weight"],
                         {"0": 50352, "1": 112728, "2": 124248, "3": 67416})

    def test_global_total(self):
        self.assertEqual(self.result["total_exchanges"], 828696)

if __name__ == "__main__":
    unittest.main()
