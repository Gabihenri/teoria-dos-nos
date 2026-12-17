import importlib.util,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/"analyze_stage583cz3ah7_49_incidence_spectrum.py"
s=importlib.util.spec_from_file_location("ah749",P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class AH749Tests(unittest.TestCase):
 def test_modular_rank_full(self):
  self.assertEqual(m.rank_mod([[1,0,1],[0,1,1]]),2)
 def test_modular_rank_deficient(self):
  self.assertEqual(m.rank_mod([[1,2,3],[2,4,6]]),1)
 def test_rank_certificate_and_zero_rows(self):
  z=m.analyze_family([["P01","P04"]],("P01","P04","P05"))
  self.assertEqual(z["rational_rank"],2)
  self.assertEqual(z["nullity_in_class_space"],1)
  self.assertEqual(z["zero_support_classes"],["P05"])
  self.assertTrue(z["rank_certificate"]["bounds_match"])
 def test_incidence_spectrum_nonnegative(self):
  z=m.analyze_family([["P01","P04"],["P04","P05"]],("P01","P04","P05"))
  self.assertEqual(z["matrix_shape"][0],3)
  self.assertTrue(all(x>=0 for x in z["singular_values"]))
 def test_invalid_manifest_edges(self):
  with self.assertRaises(ValueError):m.normalize([])
  with self.assertRaises(ValueError):m.normalize([["P99"]],("P01",))
if __name__=="__main__":unittest.main()
