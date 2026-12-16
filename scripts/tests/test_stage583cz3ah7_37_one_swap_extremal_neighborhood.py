import importlib.util,pathlib,unittest,itertools
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_37_one_swap_extremal_neighborhood.py"
s=importlib.util.spec_from_file_location("ah737",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH737Tests(unittest.TestCase):
 def test_exactly_ninety_neighbors(self):
  universe=set(m.CENTER)|{"P13"}|{f"X{i:02d}" for i in range(1,16)}
  n=m.one_swap_neighbors(m.CENTER,universe,"P13")
  self.assertEqual(len(n),90)
 def test_all_neighbors_are_one_swap_and_protect_witness(self):
  universe=set(m.CENTER)|{"P13"}|{f"X{i:02d}" for i in range(1,16)}
  for x in m.one_swap_neighbors(m.CENTER,universe,"P13"):
   q=set(x["excluded_classes"])
   self.assertNotIn("P13",q)
   self.assertEqual(len(q^set(m.CENTER)),2)
 def test_no_duplicate_neighbor(self):
  universe=set(m.CENTER)|{"P13"}|{f"X{i:02d}" for i in range(1,16)}
  n=m.one_swap_neighbors(m.CENTER,universe,"P13")
  self.assertEqual(len({tuple(x["excluded_classes"]) for x in n}),90)
 def test_center_not_in_neighbor_set(self):
  universe=set(m.CENTER)|{"P13"}|{f"X{i:02d}" for i in range(1,16)}
  n=m.one_swap_neighbors(m.CENTER,universe,"P13")
  self.assertNotIn(m.CENTER,[tuple(x["excluded_classes"]) for x in n])
if __name__=="__main__":unittest.main()
