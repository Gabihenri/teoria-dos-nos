import copy
import json
import unittest
from scripts.verify_planar_embedding_AH7_462 import FIXTURES, analyze


class PlanarEmbeddingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURES.read_text(encoding="utf-8"))

    def fixture(self, name):
        return copy.deepcopy(next(x for x in self.data["systems"] if x["name"] == name))

    def test_single_edge_has_one_face(self):
        r = analyze(self.fixture("single_edge"))
        self.assertTrue(r["planar"])
        self.assertEqual(r["components"][0]["F"], 1)

    def test_triangle_has_two_faces(self):
        r = analyze(self.fixture("triangle"))
        self.assertTrue(r["planar"])
        self.assertEqual(r["components"][0]["F"], 2)

    def test_theta_has_three_faces(self):
        r = analyze(self.fixture("theta"))
        self.assertTrue(r["planar"])
        self.assertEqual(r["components"][0]["F"], 3)

    def test_k4_has_four_faces(self):
        r = analyze(self.fixture("K4"))
        self.assertTrue(r["planar"])
        self.assertEqual(r["components"][0]["F"], 4)
        self.assertEqual(r["components"][0]["euler_characteristic"], 2)

    def test_genus_one_rosette_is_not_planar(self):
        r = analyze(self.fixture("two_loop_genus_one"))
        self.assertFalse(r["planar"])
        self.assertEqual(r["components"][0]["genus"], 1)

    def test_rejects_unpaired_dart(self):
        d = self.fixture("single_edge")
        d["edges"] = []
        with self.assertRaisesRegex(ValueError, "paired"):
            analyze(d)

    def test_rejects_duplicate_dart(self):
        d = self.fixture("single_edge")
        d["vertices"]["u"] = ["a", "a"]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            analyze(d)

    def test_rejects_unknown_edge_dart(self):
        d = self.fixture("single_edge")
        d["edges"][0][1] = "missing"
        with self.assertRaisesRegex(ValueError, "unknown"):
            analyze(d)

    def test_rejects_dart_paired_twice(self):
        d = {"vertices":{"v":["a","b","c","d"]},"edges":[["a","b"],["a","c"]]}
        with self.assertRaisesRegex(ValueError, "more than once"):
            analyze(d)


if __name__ == "__main__":
    unittest.main()
