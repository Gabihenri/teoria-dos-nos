import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_58_equality_case.py"
S=importlib.util.spec_from_file_location("ah758",P); ah=importlib.util.module_from_spec(S); S.loader.exec_module(ah)
class AH758(unittest.TestCase):
 def test_star_k1n_equality(self):
  self.assertEqual(ah.verify_graph(1,4,[(0,j) for j in range(4)])["mu"],2)
 def test_unequal_side_construction(self):
  for m,n in [(1,2),(2,3),(2,5),(3,4),(3,6),(4,7)]:
   edges=ah.extremal_construction(m,n); r=ah.verify_graph(m,n,edges)
   self.assertTrue(r["admissible"]); self.assertEqual(r["mu"],2**m)
   self.assertTrue(r["every_left_has_private_leaf"])
 def test_square_graph_strict(self):
  for m in (2,3,4):
   edges=ah.extremal_construction(m,m+1) if False else None
   # A connected square graph cannot have a private leaf at every left vertex.
   # The path on 2m vertices is an admissible test instance.
   path=[(i,i) for i in range(m)] + [(i,i-1) for i in range(1,m)]
   self.assertTrue(ah.connected_no_isolates(m,m,path))
   r=ah.verify_graph(m,m,path)
   self.assertLess(r["mu"],2**m)
 def test_equality_criterion_exhaustive_through_3(self):
  r=ah.exhaustive_check(3)
  self.assertTrue(all(x["criterion_failures"]==0 for x in r["checks"]))
 def test_disconnected_or_isolated_rejected(self):
  self.assertFalse(ah.connected_no_isolates(2,2,[(0,0),(1,1)]))
  self.assertFalse(ah.connected_no_isolates(2,2,[(0,0)]))
if __name__=="__main__": unittest.main()
