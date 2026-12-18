import copy
import json
import unittest

from scripts.verify_ribbon_rotation_AH7_461 import FIXTURES, analyze


class RibbonRotationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURES.read_text(encoding="utf-8"))

    def fixture(self, name):
        return copy.deepcopy(next(x for x in self.data["systems"] if x["name"] == name))

    def test_single_edge_is_disk(self):
        r = analyze(self.fixture("single_edge_disk"))
        self.assertEqual((r["component_count"], r["total_boundary_cycles"], r["genus_by_component"]), (1, 1, [0]))

    def test_planar_theta_has_three_boundary_cycles(self):
        r = analyze(self.fixture("planar_theta"))
        self.assertEqual((r["component_count"], r["total_boundary_cycles"], r["genus_by_component"]), (1, 3, [0]))

    def test_two_loop_rosette_is_genus_one(self):
        r = analyze(self.fixture("two_loop_torus_rosette"))
        self.assertEqual((r["component_count"], r["total_boundary_cycles"], r["genus_by_component"]), (1, 1, [1]))

    def test_rejects_unpaired_dart(self):
        d = self.fixture("single_edge_disk")
        d["edges"] = []
        with self.assertRaisesRegex(ValueError, "Unpaired darts"):
            analyze(d)

    def test_rejects_duplicate_dart_at_vertex(self):
        d = self.fixture("single_edge_disk")
        d["vertices"]["u"] = ["d1", "d1"]
        with self.assertRaisesRegex(ValueError, "Repeated dart"):
            analyze(d)

    def test_rejects_dart_in_two_vertices(self):
        d = self.fixture("single_edge_disk")
        d["vertices"]["v"] = ["d1"]
        with self.assertRaisesRegex(ValueError, "more than one vertex"):
            analyze(d)

    def test_rejects_dart_paired_twice(self):
        d = {"vertices":{"v":["a","b","c","d"]},"edges":[["a","b"],["a","c"]]}
        with self.assertRaisesRegex(ValueError, "more than one edge"):
            analyze(d)

    def test_rejects_edge_unknown_dart(self):
        d = {"vertices":{"v":["a"]},"edges":[["a","z"]]}
        with self.assertRaisesRegex(ValueError, "absent"):
            analyze(d)


if __name__ == "__main__":
    unittest.main()
