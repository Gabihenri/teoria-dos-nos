import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_505_s3_orbit_compression import encode_and_verify


class TestAH505S3OrbitCompression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = encode_and_verify()

    def test_exact_reconstruction(self):
        self.assertTrue(self.result["exact_reconstruction"])
        self.assertEqual(self.result["incidence_classes"], 8)

    def test_four_s3_orbits(self):
        self.assertEqual(self.result["s3_orbits"], 4)
        self.assertEqual(len(self.result["representatives"]), 4)

    def test_support_reduction(self):
        self.assertLess(self.result["stored_support_terms"],
                        self.result["full_support_terms"])

    def test_real_byte_accounting(self):
        self.assertGreater(self.result["full_json_bytes"], 0)
        self.assertGreater(self.result["orbit_json_bytes"], 0)
        self.assertGreater(self.result["full_gzip_bytes"], 0)
        self.assertGreater(self.result["orbit_gzip_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
