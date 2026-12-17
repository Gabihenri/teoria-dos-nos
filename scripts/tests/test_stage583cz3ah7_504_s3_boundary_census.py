import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_504_s3_boundary_census import verify

class TestAH504S3BoundaryCensus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_all_eight_classes(self):
        self.assertEqual(self.result["classes"], 8)

    def test_both_s3_generators(self):
        self.assertEqual(self.result["reversal_covariance_checks"], 8)
        self.assertEqual(self.result["cyclic_covariance_checks"], 8)

    def test_coordinate_permutations(self):
        self.assertIn("coordinates (x,y,z)->(y,x,z)", self.result["s3_generators"]["R"])
        self.assertIn("coordinates (x,y,z)->(y,z,x)", self.result["s3_generators"]["C"])

    def test_totals_by_weight(self):
        self.assertEqual(self.result["totals_by_hamming_weight"],
                         {"0": 50352, "1": 112728, "2": 124248, "3": 67416})

    def test_global_census(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)

if __name__ == "__main__":
    unittest.main()
