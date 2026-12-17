import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.verify_stage583cz3ah7_494_serialization_cost import verify


class TestAH494SerializationCost(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = verify()

    def test_census_and_radix_losslessness(self):
        self.assertEqual(self.result["valid_directed_exchanges"], 828696)
        self.assertEqual(self.result["classes"], 8)
        self.assertEqual(self.result["support_terms"]["bivariate"], 348)
        self.assertEqual(self.result["support_terms"]["radix"], 348)

    def test_all_serializations_measured(self):
        for key in ("bivariate", "laurent", "radix"):
            self.assertGreater(self.result["payload_bytes"][key], 0)
            self.assertGreater(self.result["gzip_payload_bytes"][key], 0)
            self.assertGreater(self.result["csv_bytes"][key], 0)
            self.assertGreater(self.result["csv_gzip_bytes"][key], 0)

    def test_scope_is_limited(self):
        self.assertIn("Not a universal storage benchmark", self.result["scope"])


if __name__ == "__main__":
    unittest.main()
