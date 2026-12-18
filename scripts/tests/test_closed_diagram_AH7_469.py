import copy,json,unittest
from scripts.verify_closed_diagram_AH7_469 import FIXTURE,reconstruct

class ClosedDiagramTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.diagram=json.loads(FIXTURE.read_text())["diagram"]
 def test_reconstructs_two_closed_components(self):
  r=reconstruct(copy.deepcopy(self.diagram))
  self.assertEqual(r["component_count"],2)
  self.assertEqual(r["crossing_count"],2)
  self.assertEqual(sorted(len(c) for c in r["components"]),[2,2])
 def test_each_crossing_occurs_twice(self):
  r=reconstruct(copy.deepcopy(self.diagram))
  flat=[x["crossing"] for c in r["components"] for x in c]
  self.assertEqual({x:flat.count(x) for x in set(flat)},{"X":2,"Y":2})
 def test_over_under_labels_survive(self):
  r=reconstruct(copy.deepcopy(self.diagram))
  roles=[x["over_under"] for c in r["signed_oriented_gauss_words"] for x in c]
  self.assertCountEqual(roles,["O","U","O","U"])
 def test_missing_dart_endpoint_rejected(self):
  d=copy.deepcopy(self.diagram); d["arcs"].pop()
  with self.assertRaisesRegex(ValueError,"missing"): reconstruct(d)
 def test_duplicate_endpoint_rejected(self):
  d=copy.deepcopy(self.diagram); d["arcs"][1]["source"]=copy.deepcopy(d["arcs"][0]["source"])
  with self.assertRaisesRegex(ValueError,"reused"): reconstruct(d)
 def test_incoming_as_source_rejected(self):
  d=copy.deepcopy(self.diagram); d["arcs"][0]["source"],d["arcs"][0]["target"]=d["arcs"][0]["target"],d["arcs"][0]["source"]
  with self.assertRaisesRegex(ValueError,"outgoing"): reconstruct(d)
 def test_wrong_local_sign_rejected(self):
  d=copy.deepcopy(self.diagram); d["crossings"][0]["sign"]=-1
  with self.assertRaisesRegex(ValueError,"disagrees"): reconstruct(d)
 def test_boundary_tangle_schema_not_silently_accepted(self):
  d=copy.deepcopy(self.diagram); d["boundary_ports"]=[]
  with self.assertRaisesRegex(ValueError,"schema"): reconstruct(d)

if __name__=="__main__": unittest.main()
