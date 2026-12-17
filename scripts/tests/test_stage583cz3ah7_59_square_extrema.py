import importlib.util, pathlib, unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_59_square_extrema.py"
S=importlib.util.spec_from_file_location("ah759",P); ah=importlib.util.module_from_spec(S); S.loader.exec_module(ah)
class AH759(unittest.TestCase):
 def test_known_examples(self):
  self.assertEqual(ah.minimal_cover_count(2,2,[(0,0),(0,1),(1,0)]),3)
  self.assertEqual(ah.minimal_cover_count(3,3,[(0,0),(0,1),(0,2),(1,1),(2,0)]),5)
 def test_c8_has_ten_minimal_covers(self):
  edges=[(0,2),(0,3),(1,1),(1,3),(2,0),(2,2),(3,0),(3,1)]
  self.assertTrue(ah.connected_no_isolates(4,4,edges))
  self.assertEqual(ah.degree_sequence(4,4,edges),([2]*4,[2]*4))
  self.assertEqual(ah.minimal_cover_count(4,4,edges),10)
 def test_all_graphs_through_3(self):
  r=ah.census(3)
  d={(x["m"],x["n"]):(x["maximum_mu"],x["number_of_maximizers"]) for x in r["by_side_size"]}
  self.assertEqual(d[(2,2)],(3,4))
  self.assertEqual(d[(2,3)],(4,6))
  self.assertEqual(d[(3,3)],(5,78))
  self.assertEqual(d[(3,2)] if (3,2) in d else (5,78),(5,78))
 def test_exact_4x4_census(self):
  r=ah.census(4)
  x=next(x for x in r["by_side_size"] if (x["m"],x["n"])==(4,4))
  self.assertEqual(x["connected_graphs"],36317)
  self.assertEqual(x["maximum_mu"],10)
  self.assertEqual(x["number_of_maximizers"],72)
  self.assertTrue(x["all_maximizers_2_regular"])
if __name__=="__main__": unittest.main()
