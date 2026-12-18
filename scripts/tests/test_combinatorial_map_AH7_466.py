import copy, json, unittest
from scripts.verify_combinatorial_map_AH7_466 import FIXTURES, certify, validate


class CombinatorialMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads(FIXTURES.read_text())["cases"]
    def get(self, name):
        return copy.deepcopy(next(x for x in self.cases if x["name"] == name))
    def test_relabelled_map_isomorphic(self):
        c=self.get("same_map_relabelled")
        self.assertTrue(certify(c["before"],c["after"])["isomorphic"])
    def test_changed_rotation_rejected(self):
        c=self.get("different_vertex_rotation")
        self.assertFalse(certify(c["before"],c["after"])["isomorphic"])
    def test_orientation_reversal_rejected(self):
        c=self.get("orientation_reversal_not_identified")
        self.assertFalse(certify(c["before"],c["after"])["isomorphic"])
    def test_alpha_must_be_involution(self):
        c=self.get("same_map_relabelled"); c["before"]["alpha"]["a"]="a"
        with self.assertRaisesRegex(ValueError,"permutation|involution"): validate(c["before"])
    def test_sigma_must_be_permutation(self):
        c=self.get("same_map_relabelled"); c["before"]["sigma"]["a"]="a"
        with self.assertRaisesRegex(ValueError,"permutation"): validate(c["before"])
    def test_boundary_darts_unique(self):
        c=self.get("same_map_relabelled"); c["before"]["boundary"][1]["dart"]="a"
        with self.assertRaisesRegex(ValueError,"unique"): validate(c["before"])
    def test_external_dart_must_exist(self):
        c=self.get("same_map_relabelled"); c["before"]["external_face_dart"]="ghost"
        with self.assertRaisesRegex(ValueError,"External-face"): validate(c["before"])


if __name__ == "__main__": unittest.main()
