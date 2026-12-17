import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_56_cover_count_bounds.py"
S=importlib.util.spec_from_file_location("ah756",P); ah=importlib.util.module_from_spec(S); S.loader.exec_module(ah)
class AH756(unittest.TestCase):
 def test_complete_k44_count(self):
  L=[f"l{i}" for i in range(4)]; R=[f"r{i}" for i in range(4)]
  x=ah.audit(L,R,[(u,v) for u in L for v in R])
  self.assertEqual(x["minimal_vertex_cover_count"],2)
  self.assertEqual(x["ambiguity_bits"],1.0)
 def test_connected_incomplete_has_at_least_three(self):
  x=ah.audit(["a","c"],["b","d"],[("a","b"),("c","b"),("c","d")])
  self.assertGreaterEqual(x["minimal_vertex_cover_count"],3)
 def test_matching_size_equals_minimum_cover_size(self):
  x=ah.audit(["a","b","c"],["x","y"],[("a","x"),("b","y"),("c","x")])
  self.assertEqual(x["maximum_matching_size"],2)
  self.assertTrue(x["könig_verified_by_exact_cover_enumeration"])
 def test_disconnected_product_rule(self):
  x=ah.audit(["a","b"],["x","y"],[("a","x"),("b","y")])
  self.assertEqual(x["component_cover_counts"],[2,2])
  self.assertEqual(x["minimal_vertex_cover_count"],4)
  self.assertTrue(x["component_product_equals_global_count"])
 def test_star_graph(self):
  x=ah.audit(["a","b","c"],["x"],[("a","x"),("b","x"),("c","x")])
  self.assertEqual(x["minimal_vertex_cover_count"],2)
  self.assertEqual(x["maximum_matching_size"],1)
 def test_reject_isolates(self):
  with self.assertRaises(ValueError): ah.audit(["a","b"],["x"],[("a","x")])
 def test_upper_bound(self):
  x=ah.audit(["a","b","c"],["x","y"],[("a","x"),("b","x"),("b","y"),("c","y")])
  self.assertLessEqual(x["minimal_vertex_cover_count"],2**2)
 def test_exhaustive_connected_graphs(self):
  x=ah.enumerate_connected(3)
  self.assertGreater(x["connected_graphs_tested"],0)
if __name__=="__main__": unittest.main()
