import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_48_blocker_structure.py"
s=importlib.util.spec_from_file_location("ah748",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH748Tests(unittest.TestCase):
 def test_triangle_is_antichain_and_dual(self):
  e=[["P01","P04"],["P04","P05"],["P01","P05"]]
  z=m.summarize(e,("P01","P04","P05"))
  self.assertEqual(z["blocker_count"],3)
  self.assertEqual(z["comparable_blocker_pairs"],0)
 def test_identical_support(self):
  z=m.summarize([["P01","P04"],["P01","P05"]],("P01","P04","P05"))
  self.assertIn(["P04","P05"],z["identical_support_equivalence_classes"])
 def test_intersection_histogram(self):
  z=m.summarize([["P01"],["P04"]],("P01","P04","P05"))
  self.assertEqual(z["pairwise_intersection_histogram"],{"0":1})
 def test_class_frequency_and_cooccurrence(self):
  z=m.summarize([["P01","P04"],["P01","P05"]],("P01","P04","P05"))
  self.assertEqual(z["class_frequency_in_blockers"]["P01"],1)
  self.assertEqual(z["top_class_pair_cooccurrence"]["P04-P05"],1)
 def test_reject_invalid_edges(self):
  with self.assertRaises(ValueError):m.normalize([])
  with self.assertRaises(ValueError):m.normalize([["P99"]],("P01",))
if __name__=="__main__":unittest.main()
