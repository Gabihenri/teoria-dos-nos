import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verify_stage583cz3ah7_501_reversal_compression import verify

class TestAH501ReversalCompression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary, cls.encoding = verify()

    def test_lossless_reconstruction(self):
        self.assertTrue(self.summary["exact_reconstruction"])
        self.assertEqual(self.summary["valid_directed_exchanges"], 828696)

    def test_orbit_count(self):
        self.assertEqual(self.summary["classes_original"], 8)
        self.assertEqual(self.summary["classes_stored"], 6)

    def test_storage_is_measured(self):
        self.assertGreater(self.summary["json_bytes_baseline"], 0)
        self.assertGreater(self.summary["gzip_bytes_baseline"], 0)
        self.assertEqual(len(self.encoding["classes"]), 6)

if __name__ == "__main__":
    unittest.main()
