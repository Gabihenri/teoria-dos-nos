import copy,json,unittest
from scripts.verify_relative_boundary_AH7_467 import FIXTURES,validate,certify

class RelativeBoundaryTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.data=json.loads(FIXTURES.read_text())
 def pair(self): return copy.deepcopy(self.data["equivalent_pair"])
 def test_relabelled_maps_are_relative_isomorphic(self):
  p=self.pair(); self.assertTrue(certify(p["before"],p["after"])["certified"])
 def test_invalid_outer_face_rejected(self):
  with self.assertRaisesRegex(ValueError,"outer facial walk"): validate(self.data["invalid_outer_face"])
 def test_boundary_cycle_must_be_simple(self):
  p=self.pair()["before"]; p["boundary_cycle"][2]=p["boundary_cycle"][0]
  with self.assertRaisesRegex(ValueError,"simple cycle"): validate(p)
 def test_boundary_labels_unique(self):
  p=self.pair()["before"]; p["boundary_labels"][1]=p["boundary_labels"][0]
  with self.assertRaisesRegex(ValueError,"unique label"): validate(p)
 def test_connectedness_required(self):
  p=self.pair()["before"]; p["darts"] += ["x","y"]; p["alpha"].update({"x":"y","y":"x"}); p["sigma"].update({"x":"y","y":"x"})
  with self.assertRaises(ValueError): validate(p)
 def test_fixed_point_free_alpha_required(self):
  p=self.pair()["before"]; p["alpha"]["01"]="01"
  with self.assertRaisesRegex(ValueError,"permutation|involution"): validate(p)
 def test_wrong_euler_characteristic_rejected(self):
  p=self.pair()["before"]; p["sigma"]["30"]="32"; p["sigma"]["32"]="31"; p["sigma"]["31"]="30"
  with self.assertRaises(ValueError): validate(p)

if __name__=="__main__": unittest.main()
