import json
import unittest

from scripts.verify_g2_source_provenance_AH7_459 import DATA, validate


class SourceProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_provenance_inventory(self):
        validate(self.data)

    def test_missing_archive_is_not_called_absent(self):
        self.data["source_package_audit"]["source_archive_inventory"] = "absent"
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_no_vector_claim(self):
        self.data["source_package_audit"]["vector_asset_found"] = True
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_correspondence_stays_unresolved(self):
        self.data["decision"]["figure_to_external_pd_correspondence"] = "confirmed"
        with self.assertRaises(AssertionError):
            validate(self.data)

    def test_objection_not_overstated(self):
        self.data["decision"]["barnett_objection"] = "refuted"
        with self.assertRaises(AssertionError):
            validate(self.data)


if __name__ == "__main__":
    unittest.main()
