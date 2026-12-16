import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_46_minimum_transversals.py"
s=importlib.util.spec_from_file_location("ah746",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH746Tests(unittest.TestCase):
 def test_singleton_transversal(self):
  z=m.minimum_transversals([["P01","P04"],["P01","P05"]],("P01","P04","P05"))
  self.assertEqual(z["minimum_cardinality"],1);self.assertEqual(z["solutions"],[["P01"]])
 def test_pair_minimum_transversals(self):
  z=m.minimum_transversals([["P01","P04"],["P05","P09"]],("P01","P04","P05","P09"))
  self.assertEqual(z["minimum_cardinality"],2);self.assertEqual(z["solution_count"],4)
 def test_global_intersection(self):
  z=m.minimum_transversals([["P01","P04"],["P01","P05"]],("P01","P04","P05"))
  self.assertEqual(z["global_intersection"],["P01"])
 def test_rejects_empty_family(self):
  with self.assertRaises(ValueError):m.minimum_transversals([])
 def test_rejects_invalid_class(self):
  with self.assertRaises(ValueError):m.minimum_transversals([["P99"]],("P01",))
if __name__=="__main__":unittest.main()
