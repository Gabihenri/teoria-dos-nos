import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_47_blocker_duality.py"
s=importlib.util.spec_from_file_location("ah747",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH747Tests(unittest.TestCase):
 def test_triangle_blocker_and_involution(self):
  e=[["P01","P04"],["P04","P05"],["P01","P05"]]
  b=m.blocker(e,("P01","P04","P05"))
  self.assertEqual({frozenset(x) for x in b},{frozenset(x) for x in e})
  self.assertEqual({frozenset(x) for x in m.blocker(b,("P01","P04","P05"))},{frozenset(x) for x in e})
 def test_single_edge(self):
  b=m.blocker([["P01","P04"]],("P01","P04","P05"))
  self.assertEqual({frozenset(x) for x in b},{frozenset(["P01"]),frozenset(["P04"])})
 def test_nonuniform_hypergraph(self):
  e=[["P01"],["P04","P05"]]
  b=m.blocker(e,("P01","P04","P05"))
  self.assertEqual({frozenset(x) for x in b},{frozenset(["P01","P04"]),frozenset(["P01","P05"])})
 def test_duplicate_edges_are_removed(self):
  self.assertEqual(len(m.normalize([["P01","P04"],["P04","P01"]],("P01","P04"))),1)
 def test_reject_empty_and_invalid_edges(self):
  with self.assertRaises(ValueError):m.normalize([])
  with self.assertRaises(ValueError):m.normalize([["P99"]],("P01",))
 def test_exact_blocker_involution_on_small_clutters(self):
  universe=("P01","P04","P05","P09")
  cases=[
   [["P01","P04"],["P05","P09"]],
   [["P01"],["P04","P05"]],
   [["P01","P04"],["P01","P05"],["P04","P09"]]]
  for edges in cases:
   self.assertEqual({frozenset(x) for x in m.blocker(m.blocker(edges,universe),universe)},
                    {frozenset(x) for x in m.normalize(edges,universe)})
if __name__=="__main__":unittest.main()
