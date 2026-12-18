import copy
import json
import unittest
from scripts.verify_boundary_face_incidence_AH7_464 import FIXTURES, certify


class BoundaryFaceIncidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(FIXTURES.read_text(encoding="utf-8"))["cases"]

    def case(self, name):
        return copy.deepcopy(next(c for c in self.cases if c["name"] == name))

    def test_same_partition_ignores_face_names(self):
        c = self.case("same_face_partition_and_outer_face")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_cyclic_shift_aligns_by_port_labels(self):
        c = self.case("cyclic_shift_preserves_interval_incidence")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_changed_face_partition_rejected(self):
        c = self.case("changed_boundary_face_partition")
        self.assertFalse(certify(c["before"], c["after"])["face_incidence_multiset_preserved"])

    def test_external_face_is_distinguished(self):
        c = self.case("same_partition_but_outer_face_changed")
        r = certify(c["before"], c["after"])
        self.assertTrue(r["face_incidence_multiset_preserved"])
        self.assertFalse(r["external_face_incidence_preserved"])

    def test_extra_internal_face_detected(self):
        c = self.case("extra_interior_face_detected")
        self.assertFalse(certify(c["before"], c["after"])["certified"])

    def test_rejects_missing_interval_incidence(self):
        c = self.case("same_face_partition_and_outer_face")
        c["before"]["boundary_face_by_interval"].pop()
        with self.assertRaisesRegex(ValueError, "each boundary interval"):
            certify(c["before"], c["after"])

    def test_rejects_unknown_face_label(self):
        c = self.case("same_face_partition_and_outer_face")
        c["before"]["boundary_face_by_interval"][0] = "ghost"
        with self.assertRaisesRegex(ValueError, "unknown face"):
            certify(c["before"], c["after"])

    def test_rejects_unlisted_external_face(self):
        c = self.case("same_face_partition_and_outer_face")
        c["before"]["external_face"] = "ghost"
        with self.assertRaisesRegex(ValueError, "External face"):
            certify(c["before"], c["after"])

    def test_rejects_duplicate_face_label(self):
        c = self.case("same_face_partition_and_outer_face")
        c["before"]["faces"].append("out")
        with self.assertRaisesRegex(ValueError, "unique"):
            certify(c["before"], c["after"])


if __name__ == "__main__":
    unittest.main()
