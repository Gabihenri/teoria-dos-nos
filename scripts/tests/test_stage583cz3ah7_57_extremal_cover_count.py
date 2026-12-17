import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_57_extremal_cover_count.py"
S=importlib.util.spec_from_file_location("ah757",P); ah=importlib.util.module_from_spec(S); S.loader.exec_module(ah)
class AH757(unittest.TestCase):
 def test_star_extremum(self):
  r=ah.graph_record(1,3,[("l0","r0"),("l0","r1"),("l0","r2")])
  self.assertEqual(r["mu"],2)
 def test_path_p4(self):
  r=ah.graph_record(2,2,[("l0","r0"),("l0","r1"),("l1","r1")])
  self.assertEqual(r["mu"],3)
 def test_complete_bipartite(self):
  r=ah.graph_record(3,2,[(f"l{i}",f"r{j}") for i in range(3) for j in range(2)])
  self.assertEqual(r["mu"],2)
 def test_small_extremal_census(self):
  r=ah.enumerate_extrema(2)
  table={(x["m"],x["n"]):x["maximum_mu"] for x in r["by_side_size"]}
  self.assertEqual(table,{(1,1):2,(1,2):2,(2,1):2,(2,2):3})
  self.assertEqual(r["connected_graphs_tested_total"],8)
 def test_connectedness_and_isolates_filter(self):
  self.assertIsNone(ah.graph_record(2,2,[("l0","r0")]))
 def test_3_by_3_known_extremum(self):
  edges=[("l0","r0"),("l0","r1"),("l0","r2"),("l1","r1"),("l2","r0")]
  self.assertEqual(ah.graph_record(3,3,edges)["mu"],5)
if __name__=="__main__": unittest.main()
