import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_506_stabilizer_orbit_compression import encode_and_verify


class TestAH506StabilizerOrbitCompression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = encode_and_verify()

    def test_exact_reconstruction(self):
        self.assertTrue(self.result["exact_reconstruction"])
        self.assertEqual(self.result["incidence_classes"], 8)

    def test_stabilizer_reduces_terms(self):
        self.assertLess(self.result["stabilizer_compressed_support_terms"],
                        self.result["ah505_representative_support_terms"])

    def test_four_representatives(self):
        self.assertEqual(self.result["s3_representatives"], 4)

    def test_complete_byte_accounting(self):
        self.assertGreater(self.result["ah505_json_bytes"], 0)
        self.assertGreater(self.result["ah506_json_bytes"], 0)
        self.assertGreater(self.result["ah505_gzip_bytes"], 0)
        self.assertGreater(self.result["ah506_gzip_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
