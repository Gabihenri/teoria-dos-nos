import copy
import json
import unittest
from scripts.verify_dual_face_adjacency_AH7_465 import FIXTURES, certify


class DualFaceAdjacencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(FIXTURES.read_text(encoding="utf-8"))["cases"]

    def case(self, name):
        return copy.deepcopy(next(c for c in self.cases if c["name"] == name))

    def test_face_renaming_is_ignored(self):
        c = self.case("same_dual_under_face_renaming")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_changed_internal_adjacency_rejected(self):
        c = self.case("changed_internal_dual_adjacency")
        self.assertFalse(certify(c["before"], c["after"])["marked_dual_isomorphic"])

    def test_parallel_edges_preserved(self):
        c = self.case("parallel_dual_edges_are_counted")
        self.assertTrue(certify(c["before"], c["after"])["certified"])

    def test_edge_multiplicity_change_rejected(self):
        c = self.case("different_multiplicity_rejected")
        self.assertFalse(certify(c["before"], c["after"])["certified"])

    def test_boundary_incidence_change_rejected(self):
        c = self.case("boundary_face_change_rejected")
        self.assertFalse(certify(c["before"], c["after"])["certified"])

    def test_rejects_unlisted_face_in_dual_edge(self):
        c = self.case("same_dual_under_face_renaming")
        c["before"]["internal_edges"].append(["f1", "ghost"])
        with self.assertRaisesRegex(ValueError, "listed faces"):
            certify(c["before"], c["after"])

    def test_rejects_duplicate_port(self):
        c = self.case("same_dual_under_face_renaming")
        c["before"]["ports"][1] = c["before"]["ports"][0]
        with self.assertRaisesRegex(ValueError, "unique"):
            certify(c["before"], c["after"])

    def test_rejects_incomplete_strand_matching(self):
        c = self.case("same_dual_under_face_renaming")
        c["before"]["strands"].pop()
        with self.assertRaisesRegex(ValueError, "every port exactly once"):
            certify(c["before"], c["after"])

    def test_rejects_missing_interval_face(self):
        c = self.case("same_dual_under_face_renaming")
        c["before"]["boundary_face_by_interval"].pop()
        with self.assertRaisesRegex(ValueError, "Every boundary interval"):
            certify(c["before"], c["after"])


if __name__ == "__main__":
    unittest.main()
