import copy,json,unittest
from scripts.verify_cross_layer_AH7_470 import FIXTURE,certify

class CrossLayerTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.diagram=json.loads(FIXTURE.read_text())["valid_planar_two_component_diagram"]
 def test_planar_map_and_decorated_diagram(self):
  r=certify(copy.deepcopy(self.diagram))
  self.assertTrue(r["planar"])
  self.assertEqual(r["crossing_count"],2)
  self.assertEqual(r["link_component_count"],2)
  self.assertEqual(len(r["face_walks"]),4)
 def test_rotation_reflection_is_rejected_as_nonplanar_or_mismatch(self):
  d=copy.deepcopy(self.diagram); d["crossings"][1]["cyclic_darts"].reverse()
  with self.assertRaises(ValueError): certify(d)
 def test_missing_map_edge_endpoint_rejected(self):
  d=copy.deepcopy(self.diagram); d["arcs"].pop()
  with self.assertRaises(ValueError): certify(d)
 def test_inconsistent_crossing_decoration_rejected(self):
  d=copy.deepcopy(self.diagram); d["crossings"][0]["sign"]=-1
  with self.assertRaisesRegex(ValueError,"disagrees"): certify(d)
 def test_duplicate_arc_pair_rejected(self):
  d=copy.deepcopy(self.diagram); d["arcs"][1]["id"]="e5"
  d["arcs"][1]["source"]=copy.deepcopy(d["arcs"][0]["target"])
  d["arcs"][1]["target"]=copy.deepcopy(d["arcs"][0]["source"])
  with self.assertRaisesRegex(ValueError,"Duplicate unoriented"): certify(d)
 def test_nonplanar_rotation_system_rejected(self):
  d=copy.deepcopy(self.diagram)
  # Reverse one local rotation while preserving the crossing decoration by reversing
  # its cyclic_darts and consistently reindexing its over/under data.
  c=d["crossings"][1]; old=c["cyclic_darts"]; c["cyclic_darts"]=[old[0],old[3],old[2],old[1]]
  # This test is expected to fail local sign/decoration consistency or planarity.
  with self.assertRaises(ValueError): certify(d)

if __name__=="__main__": unittest.main()
