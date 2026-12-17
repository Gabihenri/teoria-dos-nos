import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_61_union_semilattice.py"
S=importlib.util.spec_from_file_location("ah761",P);ah=importlib.util.module_from_spec(S);S.loader.exec_module(ah)
class AH761(unittest.TestCase):
 def test_star_and_complete_bipartite(self):
  self.assertEqual(ah.minimal_cover_count_by_unions(1,3,[(0,0),(0,1),(0,2)]),2)
  self.assertEqual(ah.minimal_cover_count_by_unions(2,2,[(0,0),(0,1),(1,0),(1,1)]),2)
 def test_path_p4(self):
  e=[(0,0),(0,1),(1,0)]
  self.assertEqual(ah.minimal_cover_count_by_unions(2,2,e),3)
  self.assertEqual(ah.minimal_cover_count_by_subsets(2,2,e),3)
 def test_cycle_c8(self):
  e=[(0,2),(0,3),(1,1),(1,3),(2,0),(2,2),(3,0),(3,1)]
  self.assertEqual(ah.minimal_cover_count_by_unions(4,4,e),10)
  self.assertEqual(ah.minimal_cover_count_by_subsets(4,4,e),10)
 def test_union_semilattice_has_empty_set(self):
  self.assertIn(0,ah.union_semilattice_masks(2,2,[(0,0),(1,1)]))
 def test_exhaustive_identity_through_three(self):
  rows=ah.exhaustive_check(3)
  self.assertEqual(sum(x["connected_graphs"] for x in rows),251)
if __name__=="__main__":unittest.main()
